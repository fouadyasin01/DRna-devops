import argparse
from pathlib import Path

from incident_reporter.parser import parse_log
from incident_reporter.report import generate_report


def main():
    parser = argparse.ArgumentParser(
        description="Generate incident report from log files"
    )
    parser.add_argument(
        "--log-files",
        nargs="+",
        required=True,
        help="One or more log files to analyze"
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Output markdown report file"
    )

    args = parser.parse_args()

    all_events = []

    for log_file in args.log_files:
        all_events.extend(parse_log(log_file))

    report = generate_report(all_events)

    Path(args.output).write_text(report)

    print(f"Report written to {args.output}")


if __name__ == "__main__":
    main()
