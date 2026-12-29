#!/usr/bin/env python3
"""Extract unique URL routes using length and dynamic-segment fingerprints."""

import argparse
import re
import sys
import urllib.parse


DEFAULT_PORTS = {"http": ":80", "https": ":443"}

DYNAMIC_SEGMENT_PATTERNS = [
    (
        "{uuid}",
        re.compile(
            r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-"
            r"[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$"
        ),
    ),
    ("{date}", re.compile(r"^(?:19|20)\d{2}[-_]\d{2}(?:[-_]\d{2})?$")),
    ("{num}", re.compile(r"^\d+$")),
    ("{hex}", re.compile(r"^[0-9a-fA-F]{8,}$")),
    (
        "{id}",
        re.compile(r"^(?=.*[A-Za-z])(?=.*\d)[A-Za-z0-9]{16,}$"),
    ),
    (
        "{token}",
        re.compile(r"^(?=.*[A-Za-z])(?=.*\d)[A-Za-z0-9+/=_-]{24,}$"),
    ),
]


def strip_query(url):
    """Ignore query strings: remove everything from the first '?' onward."""
    return url.split("?", 1)[0]


def default_port_suffix(url):
    """Return ':80' or ':443' if URL has an explicit default port, else ''."""
    url = strip_query(url).strip()
    if "://" not in url:
        return ""
    scheme, rest = url.split("://", 1)
    suffix = DEFAULT_PORTS.get(scheme.lower())
    if not suffix:
        return ""
    authority = rest.split("/", 1)[0]
    return suffix if authority.lower().endswith(suffix) else ""


def strip_default_port(url):
    """Remove an explicit default port (:80 for http, :443 for https)."""
    suffix = default_port_suffix(url)
    if not suffix:
        return url
    scheme, rest = url.split("://", 1)
    authority, slash, path = rest.partition("/")
    authority = authority[: -len(suffix)]
    return f"{scheme}://{authority}{slash}{path}"


def length_fingerprint(url):
    """Split URL by '/', ignore empty segments, and return comma-separated lengths."""
    normalized = strip_default_port(strip_query(url))
    segments = [segment for segment in normalized.strip().split("/") if segment]
    return ",".join(str(len(segment)) for segment in segments)


def normalize_dynamic_segment(segment):
    """Replace whole dynamic path segments (IDs, tokens, dates) with placeholders."""
    for placeholder, pattern in DYNAMIC_SEGMENT_PATTERNS:
        if pattern.fullmatch(segment):
            return placeholder
    return segment


def dynamic_fingerprint(url):
    """Build a scheme-independent route key with dynamic segments normalized."""
    normalized = strip_default_port(strip_query(url))
    parsed = urllib.parse.urlsplit(normalized)
    authority = (parsed.netloc or "").lower()
    segments = [
        normalize_dynamic_segment(urllib.parse.unquote(segment))
        for segment in parsed.path.split("/")
        if segment
    ]
    return authority + "/" + "/".join(segments)


def is_preferred_url(candidate, current):
    """Prefer URLs without explicit default ports and prefer HTTPS on ties."""
    if default_port_suffix(current) and not default_port_suffix(candidate):
        return True
    if default_port_suffix(candidate) and not default_port_suffix(current):
        return False
    current_scheme = urllib.parse.urlsplit(current).scheme.lower()
    candidate_scheme = urllib.parse.urlsplit(candidate).scheme.lower()
    return current_scheme == "http" and candidate_scheme == "https"


def extract_unique_routes(urls):
    """Deduplicate by both length fingerprint and dynamic-segment pattern."""
    seen_length = {}
    seen_dynamic = {}
    unique_urls = []
    total_removed = 0

    for url in urls:
        clean_url = strip_query(url)
        length_key = length_fingerprint(clean_url)
        dynamic_key = dynamic_fingerprint(clean_url)

        index = seen_length.get(length_key)
        if index is None:
            index = seen_dynamic.get(dynamic_key)
        if index is not None:
            total_removed += 1
            if is_preferred_url(clean_url, unique_urls[index]):
                unique_urls[index] = clean_url
            seen_length.setdefault(length_key, index)
            seen_dynamic.setdefault(dynamic_key, index)
            continue

        index = len(unique_urls)
        unique_urls.append(clean_url)
        seen_length[length_key] = index
        seen_dynamic[dynamic_key] = index

    return unique_urls, seen_length, seen_dynamic, total_removed


def extract_unique_params(urls):
    """Return unique query parameter names from all URLs, preserving first-seen order."""
    seen_params = set()
    unique_params = []

    for url in urls:
        try:
            query = urllib.parse.urlsplit(url).query
        except ValueError:
            continue
        for name, _ in urllib.parse.parse_qsl(query, keep_blank_values=True):
            if name and name not in seen_params:
                seen_params.add(name)
                unique_params.append(name)

    return unique_params


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Extract unique URL routes using segment length and "
            "dynamic-segment ({id}, {uuid}, {num}, etc.) fingerprints."
        )
    )
    parser.add_argument(
        "-l",
        "--list",
        dest="input_file",
        default="urls.txt",
        help="Path to the input file containing one URL per line (default: urls.txt)",
    )
    parser.add_argument(
        "-o",
        "--output",
        dest="output_file",
        default="all-uniq-routs.txt",
        help="Path to the output file (default: all-uniq-routs.txt)",
    )
    parser.add_argument(
        "-p",
        "--params",
        dest="params_file",
        default=None,
        help="Path to save unique query parameter names",
    )
    args = parser.parse_args()

    try:
        with open(args.input_file, "r", encoding="utf-8") as infile:
            lines = infile.readlines()
    except FileNotFoundError:
        print(f"Error: input file not found: {args.input_file}", file=sys.stderr)
        sys.exit(1)
    except OSError as error:
        print(f"Error reading {args.input_file}: {error}", file=sys.stderr)
        sys.exit(1)

    urls = [line.strip() for line in lines if line.strip()]
    unique_urls, seen_length, seen_dynamic, total_removed = extract_unique_routes(urls)

    try:
        with open(args.output_file, "w", encoding="utf-8") as outfile:
            for url in unique_urls:
                outfile.write(url + "\n")
    except OSError as error:
        print(f"Error writing {args.output_file}: {error}", file=sys.stderr)
        sys.exit(1)

    unique_params = extract_unique_params(urls)
    if args.params_file:
        try:
            with open(args.params_file, "w", encoding="utf-8") as params_out:
                for param in unique_params:
                    params_out.write(param + "\n")
        except OSError as error:
            print(f"Error writing {args.params_file}: {error}", file=sys.stderr)
            sys.exit(1)

    print(f"Total input URLs: {len(urls)}")
    print(f"Total unique length fingerprints: {len(seen_length)}")
    print(f"Total unique dynamic fingerprints: {len(seen_dynamic)}")
    print(f"Total extracted URLs: {len(unique_urls)}")
    print(f"Total removed duplicates: {total_removed}")
    print(f"Total unique parameters: {len(unique_params)}")
    print(f"Output saved to: {args.output_file}")
    if args.params_file:
        print(f"Unique parameters saved to: {args.params_file}")


if __name__ == "__main__":
    main()
