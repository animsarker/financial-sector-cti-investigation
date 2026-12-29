
# Hajime-Related IOC Cluster Investigation

## 1. Investigation Overview

Source: URLhaus
Collection date: 29 December 2026
Indicators investigated: 11
Threat category: malware_download

## 2. Observed Indicators

The selected indicators share the following URLhaus tags:

- hajime
- arm
- elf
- honeypot
- telnet

All 11 indicators were reported as online in the collected feed.

## 3. Technical Assessment

The tag combination suggests an IoT/Linux-oriented malware distribution pattern.

The ARM and ELF tags indicate associations with ARM-compatible Linux executable files.

The Telnet tag is consistent with documented Hajime propagation activity involving exposed Telnet services.

Academic research describes Hajime as a peer-to-peer IoT botnet using BitTorrent DHT infrastructure.

## 4. External Research References

1. NDSS Symposium:
   Measurement and Analysis of Hajime, a Peer-to-peer IoT Botnet.
   https://www.ndss-symposium.org/ndss-paper/measurement-and-analysis-of-hajime-a-peer-to-peer-iot-botnet/

2. University of Maryland:
   Hajime research and datasets.
   https://iot.cs.umd.edu/

3. Radware:
   Hajime – Friend or Foe?
   https://www.radware.com/security/ddos-threats-attacks/hajime-iot-botnet/

## 5. Assessment and Confidence

Assessment:
The observed URLhaus tags are consistent with characteristics
documented in research on the Hajime IoT botnet.

Confidence:
Moderate for the cluster-level association based on source tags
and corroborating technical literature.

Limitations:
- The individual payloads were not downloaded or analyzed.
- The individual IP addresses were not independently attributed.
- Shared tags do not prove common ownership or campaign membership.
- No direct command-and-control relationship was established.

## 6. Defensive Relevance

Organizations should consider:

- Restricting unnecessary exposure of Telnet services.
- Replacing default device credentials.
- Monitoring unusual outbound connections from IoT devices.
- Maintaining firmware and security updates.
- Reviewing network segmentation for IoT infrastructure.
