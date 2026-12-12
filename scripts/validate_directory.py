#!/usr/bin/env python3
"""Validate Markdown links and structure without third-party packages."""

from pathlib import Path
import sys
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"

REQUIRED_SECTIONS = [
    "## Developer Communities",
    "## Nepali Language and Developer Tools",
    "## AI, NLP and Datasets",
    "## Geospatial and Mapping",
    "## Open Data and Civic Technology",
    "## Contributing",
]


def extract_links(line):
    """Extract ordinary Markdown links from one line."""
    links = []
    cursor = 0

    while True:
        start = line.find("[", cursor)
        if start < 0:
            break

        label_end = line.find("]", start + 1)
        if label_end < 0:
            break

        if line[label_end + 1:label_end + 2] != "(":
            cursor = label_end + 1
            continue

        url_start = label_end + 2
        url_end = line.find(")", url_start)

        if url_end < 0:
            break

        label = line[start + 1:label_end]
        target = line[url_start:url_end]

        if label.strip() and target.strip():
            links.append((label, target))

        cursor = url_end + 1

    return links


def main():
    errors = []

    if not README.is_file():
        print("ERROR: README.md is missing.")
        return 1

    content = README.read_text(encoding="utf-8")

    # The README currently uses an HTML-centered title block rather than
    # a Markdown H1. Accept either form while still checking the title text.
    if not (
        content.startswith("# Awesome Nepal Dev")
        or "<h1>Awesome Nepal Dev" in content
    ):
        errors.append("README title is missing or incorrect.")

    for heading in REQUIRED_SECTIONS:
        if heading not in content:
            errors.append("Required section missing: " + heading)

    seen_urls = {}
    external_count = 0
    local_count = 0

    for line_number, line in enumerate(content.splitlines(), start=1):
        for label, target in extract_links(line):
            parts = urlsplit(target)

            if parts.scheme in ("http", "https"):
                if not parts.netloc:
                    errors.append(
                        "Line {}: invalid URL: {}".format(line_number, target)
                    )
                    continue

                if parts.netloc.lower() in ("example.org", "example.com"):
                    errors.append(
                        "Line {}: placeholder URL: {}".format(line_number, target)
                    )
                    continue

                normalized = target.rstrip("/").lower()

                if normalized in seen_urls:
                    errors.append(
                        "Line {}: duplicate URL also on line {}".format(
                            line_number, seen_urls[normalized]
                        )
                    )
                else:
                    seen_urls[normalized] = line_number

                external_count += 1

            elif not parts.scheme and not target.startswith("#"):
                local_target = target.split("#", 1)[0]

                if local_target:
                    local_path = (ROOT / local_target).resolve()

                    try:
                        local_path.relative_to(ROOT)
                    except ValueError:
                        errors.append(
                            "Line {}: local link escapes repository: {}".format(
                                line_number, target
                            )
                        )
                        continue

                    if not local_path.is_file():
                        errors.append(
                            "Line {}: local file missing: {}".format(
                                line_number, target
                            )
                        )
                    else:
                        local_count += 1

    if external_count < 10:
        errors.append(
            "Expected at least 10 external links; found {}.".format(
                external_count
            )
        )

    if errors:
        print("Directory validation failed:")
        for error in errors:
            print("- " + error)
        return 1

    print("Directory structure is valid.")
    print("External links checked:", external_count)
    print("Local file links checked:", local_count)
    print("Required sections:", len(REQUIRED_SECTIONS))
    print("External website availability is not tested.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
