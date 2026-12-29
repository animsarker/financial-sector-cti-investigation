# Cyber Threat Intelligence & IOC Investigation Report

## 1. Executive Summary

This project demonstrates a practical Cyber Threat Intelligence (CTI) workflow using publicly available threat intelligence from URLhaus.

A sample of 20 unique-host indicators associated with malware-download activity was collected, normalized, defanged, enriched with source metadata and analyzed using Python.

The investigation identified indicators tagged in connection with Hajime, Mozi, Mirai and DEVPOPPER/PolinRider-related activity. A contextual MITRE ATT&CK mapping was also prepared.

The project demonstrates IOC collection, data processing, threat research, evidence assessment and defensive security recommendations.

## 2. Project Scope and Objectives

The objectives were to:

- Collect publicly reported malicious URL indicators.
- Normalize and defang indicators for safe handling.
- Analyze IOC metadata and source-reported threat tags.
- Investigate selected malware-family and campaign associations.
- Map relevant findings to MITRE ATT&CK where evidence supports it.
- Present findings in a structured format suitable for CTI analysis.

## 3. Data Collection and Methodology

**Primary source:** URLhaus (abuse.ch)

**Collection date:** 29 December 2026

**Dataset size:** 20 unique-host indicators.

**Selection criteria:**
- URLhaus threat category: `malware_download`
- URL status at collection: `online`
- Most recently added record per unique hostname/IP.

**Processing tools:**
- Windows PowerShell
- Python 3.14
- CSV data processing
- MITRE ATT&CK framework
- Power BI Desktop (dashboard pending)

URLs were defanged before inclusion in the analysis dataset. No malicious URLs were visited, and no payloads were downloaded or executed.

## 4. IOC Analysis Results

All 20 selected records were classified by URLhaus as `malware_download` and marked `online` in the collected feed records.

### Investigation cluster distribution

| Cluster | Indicators |
|---|---:|
| Hajime | 11 |
| Mozi | 5 |
| Mirai | 1 |
| DEVPOPPER / PolinRider | 1 |
| Other | 2 |
| **Total** | **20** |

### Frequently reported URLhaus tags

| Tag | Count |
|---|---:|
| elf | 14 |
| arm | 11 |
| hajime | 11 |
| honeypot | 11 |
| telnet | 11 |
| Mozi | 5 |
| ua-wget | 3 |
| 32-bit | 2 |
| mips | 2 |
| DEVPOPPER | 1 |

Tags are not mutually exclusive. A single indicator can have multiple tags.

## 5. Threat Investigation Findings

### 5.1 Hajime Cluster

Eleven indicators carried URLhaus tags associated with Hajime, ARM, ELF, honeypot and Telnet.

Public research describes Hajime as a peer-to-peer IoT botnet associated with Linux-based devices and exposed remote-access services.

**Assessment:** The source-reported tags and published research support a contextual Hajime association. They do not independently prove that every indicator belongs to the same botnet infrastructure or campaign.

**Defensive relevance:** Secure exposed IoT services, disable unnecessary remote access, strengthen credentials and monitor suspicious network activity.

### 5.2 Mozi Cluster

Five indicators carried the Mozi tag. Two also included 32-bit, ELF and MIPS tags.

Public research describes Mozi as a peer-to-peer IoT botnet that has targeted routers and other network-connected devices.

**Assessment:** The URLhaus tags support a Mozi-related association. The architecture tags apply only to the two records where they were reported.

**Defensive relevance:** Patch network devices, replace default credentials, restrict unnecessary remote-access services and monitor suspicious outbound traffic.

### 5.3 Mirai Indicator

One indicator, URLhaus ID `4386533`, carried the source-reported tags `elf`, `mirai` and `ua-wget`.

Public research documents Mirai's association with compromised IoT devices and botnet activity.

**Assessment:** The source tags suggest a Mirai association, but the specific payload and its behaviour were not independently verified.

**Defensive relevance:** Maintain IoT firmware updates, change default credentials and monitor unexpected network connections.

### 5.4 DEVPOPPER / PolinRider-Related Indicator

One indicator, URLhaus ID `4386963`, pointed to a JavaScript file hosted through GitHub raw content infrastructure.

Its source-reported tags included DEVPOPPER, PolinRider, GitHub and JavaScript.

Public research describes PolinRider-related software supply-chain activity involving malicious JavaScript code placed in GitHub repositories.

**Assessment:** The source tags and external research support a contextual campaign association. The specific file was not downloaded or independently verified.

**Defensive relevance:** Review third-party source code, monitor unexpected repository changes, protect developer credentials and secure CI/CD pipelines.

## 6. MITRE ATT&CK Mapping

One contextual technique association was documented:

| Technique | Name | Assessment |
|---|---|---|
| T1195.002 | Compromise Software Supply Chain | Contextual association with the DEVPOPPER / PolinRider-related indicator |

The following techniques were reviewed but not treated as confirmed observations:

- **T1059.007 – JavaScript:** A JavaScript file URL was identified, but execution was not established.
- **T1110.001 – Password Guessing:** Public research discusses credential-based attacks against IoT devices, but the collected records do not independently demonstrate password guessing.

The mapping is based on public threat intelligence and contextual research, not endpoint telemetry.

## 7. Defensive Recommendations

1. Maintain an IOC monitoring and review process using reputable threat intelligence sources.
2. Investigate suspicious URLs and infrastructure before allowing connections.
3. Strengthen credentials and restrict exposed Telnet and other unnecessary remote-access services.
4. Keep IoT devices, routers and network infrastructure updated.
5. Review third-party repositories and software dependencies before integration.
6. Protect developer accounts, API tokens and CI/CD environments.
7. Correlate threat intelligence with firewall, DNS, endpoint and authentication logs when available.

## 8. Limitations

- The dataset contains only 20 indicators and is not a comprehensive threat landscape assessment.
- URLhaus tags are source-reported classifications, not independent proof of malicious behaviour.
- The `online` status reflects the collected feed records and does not establish current availability.
- No malware samples were downloaded, executed or reverse-engineered.
- No independent payload-hash, sandbox or endpoint analysis was performed.
- No geolocation or infrastructure ownership analysis was conducted.
- No direct adversary attribution or confirmed organizational compromise is established.
- MITRE ATT&CK mappings are contextual and should not be interpreted as directly observed activity.

## 9. Conclusion

This project demonstrates an entry-level CTI investigation workflow covering public IOC collection, data preparation, Python-based analysis, malware-family research and cautious ATT&CK mapping.

The findings illustrate how publicly available threat intelligence can support security monitoring and investigation while maintaining clear distinctions between reported indicators, external research and independently verified evidence.

## 10. References

### Threat Intelligence Sources
- URLhaus: https://urlhaus.abuse.ch/
- MITRE ATT&CK: https://attack.mitre.org/

### Hajime Research
- NDSS Symposium – Measurement and Analysis of Hajime, a Peer-to-peer IoT Botnet: https://www.ndss-symposium.org/ndss-paper/measurement-and-analysis-of-hajime-a-peer-to-peer-iot-botnet/
- Radware – Hajime: Friend or Foe?: https://www.radware.com/security/ddos-threats-attacks/hajime-iot-botnet/

### Mozi Research
- Microsoft Security – How to Proactively Defend Against Mozi IoT Botnet: https://www.microsoft.com/en-us/security/blog/2021/08/19/how-to-proactively-defend-against-mozi-iot-botnet/
- 360 NetLab – Mozi, Another Botnet Using DHT: https://blog.netlab.360.com/mozi-another-botnet-using-dht/

### Mirai Research
- Google Research – Understanding the Mirai Botnet: https://research.google/pubs/understanding-the-mirai-botnet/
- Cloudflare – Inside the Infamous Mirai IoT Botnet: https://blog.cloudflare.com/inside-mirai-the-infamous-iot-botnet-a-retrospective-analysis/

### DEVPOPPER / PolinRider Research
- OpenSourceMalware – PolinRider Research: https://github.com/OpenSourceMalware/PolinRider
- Socket – PolinRider Campaign Research: https://socket.dev/blog/polinrider-north-korea-linked-supply-chain-campaign-expands

---

**Project:** Cyber Threat Intelligence & IOC Investigation  
**Collection date:** 29 December 2026  
**Primary data source:** URLhaus (abuse.ch)