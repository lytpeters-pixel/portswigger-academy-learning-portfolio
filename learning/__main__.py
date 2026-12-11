"""Validate an Academy learning log without accessing external accounts."""

import argparse
from collections import Counter
from datetime import date
import json
from pathlib import Path
from urllib.parse import urlsplit

FIELDS = {"topic", "control_question", "status", "lab_url", "verified_on", "sanitized_evidence"}
STATUSES = ("planned", "in_progress", "personally_verified")


def report(items):
    if not isinstance(items, list):
        raise ValueError("learning log must be a list")
    topics = set()
    tally = Counter()
    for row in items:
        if not isinstance(row, dict) or set(row) != FIELDS:
            raise ValueError("unexpected log entry fields")
        topic = row["topic"]
        question = row["control_question"]
        if not isinstance(topic, str) or not topic.strip() or topic.casefold() in topics:
            raise ValueError("expected a distinct nonempty topic")
        if not isinstance(question, str) or not question.strip():
            raise ValueError("expected a control question")
        topics.add(topic.casefold())
        status = row["status"]
        if status not in STATUSES:
            raise ValueError("invalid learning status")
        url, stamp, note = (row[name] for name in ("lab_url", "verified_on", "sanitized_evidence"))
        if url is not None:
            if not isinstance(url, str):
                raise ValueError("URL must be a string")
            parts = urlsplit(url)
            if (parts.scheme != "https" or parts.netloc != "portswigger.net"
                    or not parts.path.startswith("/web-security/") or parts.query or parts.fragment):
                raise ValueError("use a sanitized HTTPS link under the official Academy")
        if status == "personally_verified":
            if not url or not isinstance(stamp, str) or not isinstance(note, str) or not note.strip():
                raise ValueError("verified entries need a link, completion date and personal evidence note")
            if date.fromisoformat(stamp).isoformat() != stamp or date.fromisoformat(stamp) > date.today():
                raise ValueError("invalid verification date")
        elif stamp is not None or note is not None:
            raise ValueError("reserve verification details for personally verified entries")
        tally[status] += 1
    return {status: tally[status] for status in STATUSES}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    try:
        result = report(json.loads(args.path.read_text(encoding="utf-8")))
    except (ValueError, OSError, RecursionError) as exc:
        parser.exit(2, f"Error: {exc}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
