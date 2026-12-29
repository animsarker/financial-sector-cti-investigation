# Cyber Threat Intelligence & IOC Investigation

An entry-level Cyber Threat Intelligence (CTI) project focused on collecting, analyzing and investigating publicly reported malicious indicators using URLhaus, Python and the MITRE ATT&CK framework.

## Project Overview

This project demonstrates a practical CTI workflow using publicly available threat intelligence. It covers IOC collection, data normalization, enrichment, threat research, cluster analysis and defensive recommendations.

## Objectives

- Collect publicly reported malicious URL indicators.
- Normalize and defang indicators for safe handling.
- Analyze IOC metadata using Python.
- Investigate malware-family and campaign associations.
- Develop contextual MITRE ATT&CK mappings.
- Present findings through structured reports and a Power BI dashboard.

## Tools and Technologies

- **Threat Intelligence:** URLhaus (abuse.ch)
- **Data Processing:** Python, CSV, PowerShell
- **Analysis:** Python, Power BI
- **Framework:** MITRE ATT&CK
- **Environment:** Windows 10

## Dataset

- 20 unique-host indicators.
- Collection date: 29 December 2026.
- Source: URLhaus.
- Selection: Records categorized as `malware_download` and marked `online` in the collected feed.
- Indicators were defanged before inclusion in the analysis dataset.

## Investigation Findings

| Cluster | Indicators |
|---|---:|
| Hajime | 11 |
| Mozi | 5 |
| Mirai | 1 |
| DEVPOPPER / PolinRider | 1 |
| Other | 2 |
| **Total** | **20** |

## Repository Structure

```text
financial-sector-cti-investigation/
│
├── data/
│   ├── raw_iocs.csv
│   └── enriched_iocs.csv
│
├── scripts/
│   └── analyze_iocs.py
│
├── reports/
│   ├── cti_investigation_report.md
│   ├── hajime_cluster_investigation.md
│   ├── mozi_cluster_investigation.md
│   ├── mirai_ioc_investigation.md
│   ├── devpopper_investigation.md
│   ├── mitre_attack_mapping.md
│   └── ioc_analysis_summary.txt
│
├── dashboard/
│   └── financial-sector-cti-investigation.pbix
│
├── .gitignore
└── README.md
```

## Safety and Limitations

- No malicious URLs were visited.
- No malware samples were downloaded or executed.
- URLhaus tags are source-reported classifications and do not independently establish attribution.
- No malware reverse engineering, endpoint telemetry analysis or confirmed incident investigation was performed.
- Findings are based on a limited public IOC sample and should not be interpreted as a comprehensive threat assessment.

## Project Status

IOC collection, Python analysis, threat investigations, MITRE ATT&CK mapping, Power BI dashboard development and repository publication have been completed. The project demonstrates an end-to-end entry-level CTI investigation workflow using publicly available threat intelligence.

## Data Source

[URLhaus – abuse.ch](https://urlhaus.abuse.ch/)

[MITRE ATT&CK](https://attack.mitre.org/)
