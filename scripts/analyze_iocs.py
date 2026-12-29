
import csv
import re
from collections import Counter
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "raw_iocs.csv"
OUTPUT_FILE = BASE_DIR / "data" / "enriched_iocs.csv"
REPORT_FILE = BASE_DIR / "reports" / "ioc_analysis_summary.txt"


def extract_host(indicator):
    """Extract a defanged hostname or IP address."""
    match = re.search(r"://([^/:]+)", indicator)

    if match:
        return match.group(1)

    return "Unknown"


def main():
    # Load source IOC records
    with open(INPUT_FILE, "r", encoding="utf-8-sig", newline="") as file:
        records = list(csv.DictReader(file))

    if not records:
        print("No IOC records found.")
        return

    # Add analysis fields
    for record in records:
        host = extract_host(record["indicator"])

        record["host"] = host
        record["indicator_type"] = "URL"
        record["source"] = "URLhaus"

    # Calculate summary statistics
    total_iocs = len(records)

    threat_counts = Counter(
        record["threat_category"] for record in records
    )

    status_counts = Counter(
        record["url_status"] for record in records
    )

    tag_counts = Counter()

    for record in records:
        tags = record["tags"].split(",")
        for tag in tags:
            if tag.strip():
                tag_counts[tag.strip()] += 1

    # Export enriched dataset
    fieldnames = list(records[0].keys())

    with open(OUTPUT_FILE, "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    # Generate analysis report
    report = [
        "CYBER THREAT INTELLIGENCE - IOC ANALYSIS",
        "=" * 45,
        "",
        f"Total indicators analyzed: {total_iocs}",
        "",
        "Threat category distribution:",
    ]

    for category, count in threat_counts.most_common():
        report.append(f"- {category}: {count}")

    report.extend(["", "URL status distribution:"])

    for status, count in status_counts.most_common():
        report.append(f"- {status}: {count}")

    report.extend(["", "Most frequent URLhaus tags:"])

    for tag, count in tag_counts.most_common(10):
        report.append(f"- {tag}: {count}")

    report.extend([
        "",
        "Methodology:",
        "- Source: URLhaus public threat intelligence feed.",
        "- Indicators were selected from online malware_download records.",
        "- URLs were defanged before analysis.",
        "- No malicious URLs or payloads were accessed or executed.",
        "",
        "Limitations:",
        "- Analysis is based on a sample of 20 unique-host indicators.",
        "- URLhaus classifications are source-reported intelligence.",
        "- Findings do not independently establish malware attribution.",
    ])

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(report))

    print("IOC analysis completed successfully.")
    print(f"Total indicators: {total_iocs}")
    print(f"Enriched dataset: {OUTPUT_FILE}")
    print(f"Analysis report: {REPORT_FILE}")


if __name__ == "__main__":
    main()
