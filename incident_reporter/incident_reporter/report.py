from collections import Counter


def generate_report(events):
    report = "\n\n# Incident Report\n\n"

    report += "## Summary\n"
    report += f"Total Errors: {len(events)}\n\n"

    types = Counter(event["type"] for event in events)

    if types:
        report += "Error Breakdown:\n"
        for t, count in types.items():
            report += f"- {t}: {count}\n"
    else:
        report += "No errors detected.\n"

    report += "\n## Timeline of Events\n\n"
    report += "| Timestamp | Event |\n"
    report += "|-----------|-------|\n"

    for event in events:
        report += f"| {event['timestamp']} | {event['type']} |\n"

    report += "\n## Root Cause Analysis\n\n"

    if types:
        most_common = types.most_common(1)[0]

        report += (
            f"Based on frequency analysis of detected events, the most recurring error type was:\n      {most_common[0]} "
            f" ({most_common[1]} occurrences)\n\n"
        )
    else:
        report += "No root cause identified.\n\n"

    return report
