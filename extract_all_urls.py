#!/usr/bin/env python3
"""Extract URLs for a domain from CDX APIs and search engine dorks."""

import argparse
import base64
import html
import os
import re
import shlex
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
)

DORK_EXCLUDED_SUBDOMAINS = (
    "www",
    "docs",
    "help",
    "support",
    "static",
    "cdn",
    "assets",
    "images",
    "img",
    "fonts",
    "download",
    "downloads",
)


def build_dork(domain):
    parts = [f"site:{domain}"]
    parts.extend(f"-{name}" for name in DORK_EXCLUDED_SUBDOMAINS)
    return " ".join(parts)


ARCHIVE_EXCLUDED_EXTENSIONS = (
    ".js",
    ".gif",
    ".jpg",
    ".jpeg",
    ".png",
    ".css",
    ".gz",
    ".svg",
    ".ico",
    ".webp",
    ".avif",
    ".bmp",
    ".txt",
    ".pdf",
    ".xml",
    ".json",
    ".map",
    ".mp4",
    ".webm",
    ".ogv",
    ".mov",
    ".mp3",
    ".wav",
    ".ogg",
    ".flac",
    ".aac",
    ".m4a",
    ".woff",
    ".woff2",
    ".ttf",
    ".otf",
    ".eot",
    ".zip",
    ".rar",
    ".7z",
    ".tar",
)


def has_excluded_archive_extension(url):
    path = urllib.parse.urlparse(url).path.lower()
    return path.endswith(ARCHIVE_EXCLUDED_EXTENSIONS)


MAX_PATH_SEGMENTS = 12
MAX_REPEATED_PATH_SEGMENT = 2
OPAQUE_TOKEN_MIN_LENGTH = 40
OPAQUE_TOKEN_RE = re.compile(r"^[A-Za-z0-9_\-+=%~.]+$")


def _looks_like_opaque_token(segment):
    """Detect long base64/random tokens (IDs, verify tokens, crawler seeds)."""
    if len(segment) < OPAQUE_TOKEN_MIN_LENGTH:
        return False
    if not OPAQUE_TOKEN_RE.match(segment):
        return False
    return (
        any(ch.islower() for ch in segment)
        and any(ch.isupper() for ch in segment)
        and any(ch.isdigit() for ch in segment)
    )


def is_junk_url(url):
    """Reject malformed, crawler-trap, and token-only URLs."""
    if any(ch.isspace() for ch in url):
        return True
    try:
        parsed = urllib.parse.urlparse(url)
    except ValueError:
        return True
    if "*" in (parsed.hostname or "") or "@" in parsed.netloc:
        return True

    segments = [
        urllib.parse.unquote(segment)
        for segment in parsed.path.split("/")
        if segment
    ]
    if len(segments) > MAX_PATH_SEGMENTS:
        return True

    normalized = [segment.lower() for segment in segments]
    if normalized:
        counts = {}
        for segment in normalized:
            counts[segment] = counts.get(segment, 0) + 1
            if counts[segment] >= MAX_REPEATED_PATH_SEGMENT:
                return True

    if any(_looks_like_opaque_token(segment) for segment in segments):
        return True
    return False


def normalize_domain(value):
    value = value.strip()
    parsed = urllib.parse.urlparse(value if "://" in value else "//" + value)
    host = parsed.hostname or value
    return host.lower().lstrip("*.").strip(".")


def fetch_text(url, timeout):
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,text/plain,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
        },
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        return response.read().decode(charset, errors="replace")


def fetch_lines(url, timeout, total_timeout=None):
    request = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept": "text/plain,*/*;q=0.8"},
    )
    # total_timeout limits how long we wait for the response to start.
    # Once the server starts streaming, lines are read until EOF; timeout
    # remains the per-read inactivity timeout so an active response is not
    # cut off early.
    request_timeout = timeout
    if total_timeout is not None:
        request_timeout = max(1, min(timeout, total_timeout))
    with urllib.request.urlopen(request, timeout=request_timeout) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        while True:
            raw_line = response.readline()
            if not raw_line:
                break
            yield raw_line.decode(charset, errors="replace").strip()


def from_arquivo(domain, timeout):
    query = urllib.parse.urlencode(
        [
            ("url", domain),
            ("matchType", "domain"),
            ("output", "text"),
            ("filter", "=mime:text/html"),
            ("filter", "=status:200"),
            ("fields", "url"),
        ]
    )
    endpoint = "https://arquivo.pt/wayback/cdx?" + query
    return [
        line
        for line in fetch_lines(endpoint, timeout)
        if line.startswith(("http://", "https://"))
        and is_search_result_url(line, domain)
    ]


def from_wayback(domain, timeout, total_timeout=None, retries=4):
    query = urllib.parse.urlencode(
        [
            ("url", domain),
            ("matchType", "domain"),
            ("output", "text"),
            ("filter", "statuscode:200"),
            ("filter", "mimetype:text/html"),
            ("fl", "original"),
            ("collapse", "urlkey"),
        ]
    )
    endpoints = [
        "https://web.archive.org/cdx/search/cdx?" + query,
        "http://web.archive.org/cdx/search/cdx?" + query,
    ]
    deadline = (
        time.monotonic() + total_timeout if total_timeout is not None else None
    )
    results = []
    seen = set()
    last_error = None

    for attempt in range(max(1, retries)):
        if deadline is not None and time.monotonic() >= deadline:
            break
        remaining = None
        if deadline is not None:
            remaining = max(1.0, deadline - time.monotonic())
        endpoint = endpoints[attempt % len(endpoints)]
        try:
            for line in fetch_lines(endpoint, timeout, remaining):
                if (
                    line not in seen
                    and line.startswith(("http://", "https://"))
                    and is_search_result_url(line, domain)
                ):
                    seen.add(line)
                    results.append(line)
            return results
        except Exception as error:
            last_error = error
            if results:
                print(
                    f"[wayback] warning: using {len(results)} partial URLs ({error})",
                    file=sys.stderr,
                )
                return results
            status = getattr(error, "code", None)
            retryable = status is None or status in (
                403,
                408,
                425,
                429,
                500,
                502,
                503,
                504,
            )
            if not retryable or attempt + 1 >= retries:
                break
            delay = min(2 ** attempt, 10)
            if isinstance(error, urllib.error.HTTPError):
                try:
                    retry_after = error.headers.get("Retry-After")
                    if retry_after:
                        delay = max(delay, min(int(retry_after.strip()), 15))
                except Exception:
                    pass
            if deadline is not None and time.monotonic() + delay >= deadline - 1:
                break
            time.sleep(delay)

    if last_error is not None:
        raise last_error
    return results


def is_in_domain(url, domain):
    try:
        host = (urllib.parse.urlparse(url).hostname or "").lower()
    except ValueError:
        return False
    return host == domain or host.endswith("." + domain)


def is_excluded_subdomain(url, domain):
    try:
        host = (urllib.parse.urlparse(url).hostname or "").lower()
    except ValueError:
        return False
    if host == domain or not host.endswith("." + domain):
        return False
    relative = host[: -(len(domain) + 1)]
    return relative.split(".", 1)[0] in DORK_EXCLUDED_SUBDOMAINS


def is_search_result_url(url, domain):
    return (
        is_in_domain(url, domain)
        and not is_excluded_subdomain(url, domain)
        and not has_excluded_archive_extension(url)
        and not is_junk_url(url)
    )


def unwrap_link(href):
    if href.startswith("//"):
        href = "https:" + href

    parsed = urllib.parse.urlparse(href)
    query = urllib.parse.parse_qs(parsed.query)

    # DuckDuckGo redirect: /l/?uddg=<url>
    if "uddg" in query:
        return query["uddg"][0]

    # Bing redirect: /ck/a?...&u=a1<base64url>
    if parsed.netloc.lower().endswith("bing.com") and "/ck/a" in parsed.path:
        encoded = query.get("u", [""])[0]
        if not encoded:
            return ""
        if encoded.startswith("a1"):
            encoded = encoded[2:]
        encoded += "=" * (-len(encoded) % 4)
        try:
            return base64.urlsafe_b64decode(encoded).decode("utf-8", errors="replace")
        except ValueError:
            return ""

    # Google redirect: /url?q=<url>
    if parsed.path == "/url" and "q" in query:
        return query["q"][0]

    return href


def extract_html_urls(page, domain):
    urls = []
    for raw_href in re.findall(r'href\s*=\s*["\']([^"\']+)["\']', page, re.I):
        target = unwrap_link(html.unescape(raw_href).strip())
        if target.startswith(("http://", "https://")) and is_search_result_url(target, domain):
            urls.append(target)
    return urls


def find_link_by_marker(page, marker, base_url):
    for tag in re.findall(r"<a\b[^>]*>", page, re.I):
        if marker.lower() in tag.lower():
            match = re.search(r'href\s*=\s*["\']([^"\']+)', tag, re.I)
            if match:
                return urllib.parse.urljoin(base_url, html.unescape(match.group(1)))
    return None


def search_google_http(domain, max_pages, timeout):
    dork = build_dork(domain)
    url = "https://www.google.com/search?" + urllib.parse.urlencode(
        {"q": dork, "udm": "14", "hl": "en"}
    )
    results = []
    seen_page_urls = set()
    seen_urls = set()

    for _ in range(max_pages):
        if not url or url in seen_page_urls:
            break
        seen_page_urls.add(url)
        page = fetch_text(url, timeout)
        if "/httpservice/retry/enablejs" in page or "enablejs" in page.lower():
            print(
                "[google] warning: HTTP search response requires JavaScript; skipping HTTP results",
                file=sys.stderr,
            )
            break
        new_urls = 0
        for target in extract_html_urls(page, domain):
            if target not in seen_urls:
                seen_urls.add(target)
                results.append(target)
                new_urls += 1
        if new_urls == 0:
            break
        url = find_link_by_marker(page, "pnnext", "https://www.google.com")
        if url:
            time.sleep(1)

    return results


def search_duckduckgo_http(domain, max_pages, timeout):
    dork = build_dork(domain)
    seen_pages = set()
    seen_urls = set()
    results = []
    offset = None

    for _ in range(max_pages):
        params = {"q": dork, "kl": "us-en"}
        if offset is not None:
            params["s"] = offset
        page_url = "https://html.duckduckgo.com/html/?" + urllib.parse.urlencode(params)

        if page_url in seen_pages:
            break
        seen_pages.add(page_url)

        page = fetch_text(page_url, timeout)
        lower_page = page.lower()
        if (
            "anomaly" in lower_page
            or "select all squares containing a duck" in lower_page
            or "bots use duckduckgo too" in lower_page
        ):
            print(
                "[duckduckgo] warning: blocked by anti-bot challenge",
                file=sys.stderr,
            )
            break
        new_urls = 0
        for target in extract_html_urls(page, domain):
            if target not in seen_urls:
                seen_urls.add(target)
                results.append(target)
                new_urls += 1

        if new_urls == 0:
            break

        next_offset = None
        match = re.search(
            r'<input[^>]*name=["\']s["\'][^>]*value=["\'](\d+)["\']', page, re.I
        )
        if not match:
            match = re.search(
                r'<input[^>]*value=["\'](\d+)["\'][^>]*name=["\']s["\']', page, re.I
            )
        if match:
            next_offset = match.group(1)
        else:
            next_url = find_link_by_marker(page, "next", "https://html.duckduckgo.com")
            if next_url:
                next_offset = urllib.parse.parse_qs(
                    urllib.parse.urlparse(next_url).query
                ).get("s", [None])[0]

        if next_offset is None:
            break
        offset = next_offset
        time.sleep(1)

    return results


def search_bing(domain, max_pages, timeout):
    # Bing HTML is challenge-protected; its RSS endpoint returns real results.
    # Depending on the domain, Bing's regional index may return unrelated
    # fallback results unless the US market and/or a plain site: query is used.
    del max_pages
    variants = [
        (f"site:{domain}", {}),
        (
            build_dork(domain),
            {"cc": "US", "setmkt": "en-US", "setlang": "en-US"},
        ),
        (
            f"site:{domain}",
            {"cc": "US", "setmkt": "en-US", "setlang": "en-US"},
        ),
        (build_dork(domain), {}),
    ]

    results = []
    seen = set()
    parsed_any = False
    last_error = None
    for dork, market in variants:
        endpoint = "https://www.bing.com/search?" + urllib.parse.urlencode(
            {"format": "rss", "q": dork, "count": 50, **market}
        )
        try:
            page = fetch_text(endpoint, timeout)
            root = ET.fromstring(page)
        except Exception as error:
            last_error = error
            continue

        parsed_any = True
        for item in root.findall(".//item"):
            link = (item.findtext("link") or "").strip()
            if (
                link.startswith(("http://", "https://"))
                and is_search_result_url(link, domain)
                and link not in seen
            ):
                seen.add(link)
                results.append(link)
        if len(results) >= 10:
            break

    if not parsed_any and last_error is not None:
        raise last_error
    return results


def default_gateway():
    try:
        with open("/proc/net/route", "r", encoding="utf-8") as handle:
            next(handle)
            for line in handle:
                fields = line.split()
                if len(fields) > 2 and fields[1] == "00000000":
                    raw = fields[2]
                    return ".".join(
                        str(int(raw[index : index + 2], 16)) for index in (6, 4, 2, 0)
                    )
    except OSError:
        pass
    return None


def find_cdp_url():
    for variable in ("CHROME_CDP_URL", "CDP_URL", "BROWSER_CDP_URL"):
        value = os.environ.get(variable, "").strip()
        if value:
            return value

    candidates = ["http://127.0.0.1:9222", "http://127.0.0.1:10001"]
    gateway = default_gateway()
    if gateway:
        candidates.extend(
            [f"http://{gateway}:9222", f"http://{gateway}:10001"]
        )

    for candidate in candidates:
        try:
            request = urllib.request.Request(
                candidate + "/json/version",
                headers={"User-Agent": USER_AGENT},
            )
            with urllib.request.urlopen(request, timeout=2) as response:
                if response.status == 200:
                    return candidate
        except Exception:
            continue
    return None


def open_browser():
    cdp_url = find_cdp_url()
    if not cdp_url:
        return None
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return None

    playwright = sync_playwright().start()
    try:
        browser = playwright.chromium.connect_over_cdp(cdp_url, timeout=8000)
        if not browser.contexts:
            browser.close()
            playwright.stop()
            return None
        return {
            "playwright": playwright,
            "browser": browser,
            "context": browser.contexts[0],
        }
    except Exception:
        playwright.stop()
        return None


def close_browser(session):
    if not session:
        return
    try:
        session["browser"].close()
    except Exception:
        pass
    try:
        session["playwright"].stop()
    except Exception:
        pass


def browser_google(context, domain, max_pages, timeout):
    dork = build_dork(domain)
    page = context.new_page()
    results = []
    seen_urls = set()
    resolved_links = {}

    try:
        url = "https://www.google.com/search?" + urllib.parse.urlencode(
            {"q": dork, "udm": "14", "hl": "en"}
        )
        for _ in range(max_pages):
            page.goto(url, timeout=timeout * 1000, wait_until="domcontentloaded")
            page.wait_for_timeout(2500)

            anchors = page.eval_on_selector_all(
                "a[href]",
                "els => els.map(a => ({"
                "href: a.getAttribute('href') || '',"
                "cite: Array.from(a.querySelectorAll('cite')).map(c => c.innerText).join(' ')"
                "}))",
            )
            new_urls = 0
            for anchor in anchors:
                href = anchor["href"]
                target = ""

                if "/goto?url=" in href:
                    goto_url = urllib.parse.urljoin(
                        "https://www.google.com", html.unescape(href)
                    )
                    if goto_url in resolved_links:
                        target = resolved_links[goto_url]
                    else:
                        try:
                            response = context.request.get(
                                goto_url,
                                max_redirects=0,
                                timeout=timeout * 1000,
                            )
                            target = response.headers.get("location", "")
                        except Exception:
                            target = ""
                        resolved_links[goto_url] = target
                else:
                    target = unwrap_link(
                        urllib.parse.urljoin(page.url, html.unescape(href))
                    )

                if not (
                    target.startswith(("http://", "https://"))
                    and is_search_result_url(target, domain)
                ):
                    cite = anchor.get("cite", "").strip()
                    if cite.startswith(("http://", "https://")):
                        target = cite.replace(" › ", "/").replace("›", "/")

                if (
                    target.startswith(("http://", "https://"))
                    and is_search_result_url(target, domain)
                    and target not in seen_urls
                ):
                    seen_urls.add(target)
                    results.append(target)
                    new_urls += 1

            if new_urls == 0:
                break

            next_href = None
            next_element = page.query_selector("a#pnnext")
            if next_element:
                next_href = next_element.get_attribute("href")
            if not next_href:
                break
            url = urllib.parse.urljoin("https://www.google.com", next_href)
            time.sleep(1)
    finally:
        page.close()

    return results


def browser_duckduckgo(context, domain, max_pages, timeout):
    dork = build_dork(domain)
    page = context.new_page()
    results = []
    seen_urls = set()

    try:
        url = "https://duckduckgo.com/?" + urllib.parse.urlencode(
            {"q": dork, "ia": "web"}
        )
        page.goto(url, timeout=timeout * 1000, wait_until="domcontentloaded")
        page.wait_for_timeout(4000)

        for page_index in range(max_pages):
            if page_index > 0:
                button = page.query_selector(
                    "#more-results, button[data-testid='more-results'], "
                    "a[aria-label='Next page'], a[aria-label='Next']"
                )
                if not button:
                    break
                button.click()
                page.wait_for_timeout(3000)

            hrefs = page.eval_on_selector_all(
                "a[href]", "els => els.map(a => a.href)"
            )
            new_urls = 0
            for href in hrefs:
                target = unwrap_link(href)
                if (
                    target.startswith(("http://", "https://"))
                    and is_search_result_url(target, domain)
                    and target not in seen_urls
                ):
                    seen_urls.add(target)
                    results.append(target)
                    new_urls += 1
            if new_urls == 0:
                break

        if not results:
            body = page.locator("body").inner_text(timeout=3000).lower()
            if (
                "bots use duckduckgo too" in body
                or "select all squares containing a duck" in body
                or "anomaly" in body
            ):
                print(
                    "[duckduckgo] warning: blocked by anti-bot challenge",
                    file=sys.stderr,
                )
    finally:
        page.close()

    return results


def search_google(domain, max_pages, timeout, browser):
    try:
        results = search_google_http(domain, max_pages, timeout)
    except Exception:
        results = []
    if results or not browser:
        return results
    try:
        return browser_google(browser["context"], domain, max_pages, timeout)
    except Exception:
        return []


def search_duckduckgo(domain, max_pages, timeout, browser):
    try:
        results = search_duckduckgo_http(domain, max_pages, timeout)
    except Exception:
        results = []
    if results or not browser:
        return results
    try:
        return browser_duckduckgo(browser["context"], domain, max_pages, timeout)
    except Exception:
        return []


def save_with_uniq(raw_path, output_path):
    command = f"sort {shlex.quote(raw_path)} | uniq > {shlex.quote(output_path)}"
    subprocess.run(command, shell=True, check=True)


def main():
    parser = argparse.ArgumentParser(
        description="Extract domain URLs from CDX APIs and search engine dorks."
    )
    parser.add_argument("-d", "--domain", required=True, help="Target domain")
    parser.add_argument(
        "-o",
        "--output",
        default="all-urls.txt",
        help="Output file (default: all-urls.txt)",
    )
    parser.add_argument(
        "--max-pages",
        type=int,
        default=5,
        help="Maximum result pages per search engine (default: 5)",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=60,
        help="HTTP timeout in seconds (default: 60)",
    )
    parser.add_argument(
        "--wayback-timeout",
        type=int,
        default=60,
        help="Seconds allowed to establish Wayback response/retry window; streaming continues to EOF (default: 60)",
    )
    parser.add_argument(
        "--wayback-retries",
        type=int,
        default=4,
        help="Maximum Wayback attempts on transient errors (default: 4)",
    )
    args = parser.parse_args()

    domain = normalize_domain(args.domain)
    if not domain:
        print("Error: invalid domain", file=sys.stderr)
        sys.exit(1)

    browser = open_browser()
    wayback_timeout = args.wayback_timeout if args.wayback_timeout > 0 else None
    sources = [
        ("arquivo", lambda: from_arquivo(domain, args.timeout)),
        (
            "wayback",
            lambda: from_wayback(
                domain,
                args.timeout,
                wayback_timeout,
                max(1, args.wayback_retries),
            ),
        ),
        ("google", lambda: search_google(domain, args.max_pages, args.timeout, browser)),
        ("bing", lambda: search_bing(domain, args.max_pages, args.timeout)),
        (
            "duckduckgo",
            lambda: search_duckduckgo(domain, args.max_pages, args.timeout, browser),
        ),
    ]

    raw_fd, raw_path = tempfile.mkstemp(prefix="all_urls_", suffix=".txt")
    try:
        with os.fdopen(raw_fd, "w", encoding="utf-8") as raw_file:
            for name, func in sources:
                try:
                    urls = func()
                except Exception as error:
                    print(f"[{name}] error: {error}", file=sys.stderr)
                    continue

                count = 0
                for url in urls:
                    url = url.strip()
                    if url:
                        raw_file.write(url + "\n")
                        count += 1
                print(f"[{name}] {count} URLs")

        try:
            save_with_uniq(raw_path, args.output)
        except (subprocess.CalledProcessError, OSError) as error:
            print(f"Error saving output: {error}", file=sys.stderr)
            sys.exit(1)
    finally:
        close_browser(browser)
        if os.path.exists(raw_path):
            os.unlink(raw_path)

    try:
        with open(args.output, "r", encoding="utf-8") as handle:
            unique_count = sum(1 for _ in handle)
    except OSError as error:
        print(f"Error reading output: {error}", file=sys.stderr)
        sys.exit(1)

    print(f"Saved {unique_count} unique URLs to {args.output}")


if __name__ == "__main__":
    main()
