#!/usr/bin/env python3
"""Extract unique URL routes using segment character-length fingerprints only."""

import argparse
import sys
import urllib.parse


DEFAULT_PORTS = {"http": ":80", "https": ":443"}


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


def extract_unique_routes(urls):
    """Keep one URL per unique length fingerprint, preserving first-seen order."""
    seen_fingerprints = set()
    unique_urls = []
    index_by_fingerprint = {}
    total_removed = 0

    for url in urls:
        clean_url = strip_query(url)
        fingerprint = length_fingerprint(clean_url)
        if fingerprint in seen_fingerprints:
            total_removed += 1
            index = index_by_fingerprint[fingerprint]
            # Prefer the URL without an explicit default port (:80 / :443).
            if default_port_suffix(unique_urls[index]) and not default_port_suffix(clean_url):
                unique_urls[index] = clean_url
        else:
            seen_fingerprints.add(fingerprint)
            index_by_fingerprint[fingerprint] = len(unique_urls)
            unique_urls.append(clean_url)

    return unique_urls, seen_fingerprints, total_removed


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
        description="Extract unique URL routes by segment character-length fingerprints."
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
    unique_urls, seen_fingerprints, total_removed = extract_unique_routes(urls)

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
    print(f"Total unique fingerprints: {len(seen_fingerprints)}")
    print(f"Total extracted URLs: {len(unique_urls)}")
    print(f"Total removed duplicates: {total_removed}")
    print(f"Total unique parameters: {len(unique_params)}")
    print(f"Output saved to: {args.output_file}")
    if args.params_file:
        print(f"Unique parameters saved to: {args.params_file}")


if __name__ == "__main__":
    main()
