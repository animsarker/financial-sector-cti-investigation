
# Mozi-Related IOC Cluster Investigation

## 1. Investigation Overview

Source: URLhaus
Collection date: 29 December 2026
Indicators investigated: 5
Threat category: malware_download

## 2. Observed Indicators

Five indicators in the collected dataset contain the Mozi tag.

Two indicators additionally contain:
- 32-bit
- ELF
- MIPS

These tags suggest an association with 32-bit MIPS executable files.

## 3. Technical Assessment

Mozi is an IoT botnet that uses a peer-to-peer architecture based on a Distributed Hash Table (DHT) protocol.

Documented propagation methods include:
- Exploitation of weak or default Telnet credentials.
- Exploitation of known vulnerabilities in IoT devices.
- Distribution of malware payloads to compromised devices.

Commonly targeted devices include routers and digital video recorders.

Documented potential impacts include DDoS attacks, data exfiltration and remote payload execution.

## 4. External Research References

1. Microsoft Security:
   How to proactively defend against Mozi IoT botnet
   https://www.microsoft.com/en-us/security/blog/2021/08/19/how-to-proactively-defend-against-mozi-iot-botnet/

2. 360 NetLab:
   Mozi, Another Botnet Using DHT
   https://blog.netlab.360.com/mozi-another-botnet-using-dht/

3. Cyber Swachhta Kendra:
   Mozi IoT Botnet
   https://www.csk.gov.in/alerts/MoziIoTBotnet.html

4. ESET Research:
   Who killed Mozi? Finally putting the IoT zombie botnet in its grave
   https://www.eset.com/blog/en/research/who-killed-mozi-finally-putting-the-iot-zombie-botnet-in-its-grave/

## 5. Assessment and Confidence

Assessment:
The URLhaus tags are consistent with documented characteristics
of the Mozi IoT botnet.

Confidence:
Moderate for the source-tag-based cluster association.
The two MIPS/ELF records provide additional architecture context.

Limitations:
- Individual payloads were not downloaded or analyzed.
- Individual IP addresses were not independently attributed.
- The five records are not proven to belong to one campaign.
- No direct botnet communication was observed.

## 6. Defensive Relevance

Recommended defensive measures:

- Disable unnecessary Telnet access.
- Replace default device credentials.
- Patch vulnerable routers and IoT devices.
- Monitor unusual outbound network traffic.
- Segment IoT devices from critical corporate networks.
- Monitor suspicious DHT-related traffic where appropriate.
