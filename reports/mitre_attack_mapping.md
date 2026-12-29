# MITRE ATT&CK Mapping – CTI Investigation

## 1. Mapping Approach

This mapping uses URLhaus metadata and publicly available research on the associated malware families and campaigns.

The mapping distinguishes between:
- **Observed evidence:** Information present in the collected URLhaus records.
- **External research:** Behaviour documented by independent security researchers.
- **Assessment:** A cautious ATT&CK technique association based on the available evidence.

A technique is not considered directly observed merely because it is associated with a malware family.

## 2. Technique Mapping

### T1195.002 – Compromise Software Supply Chain

- **Tactic:** Initial Access
- **Related cluster:** DEVPOPPER / PolinRider
- **Evidence type:** External research; source-tag association
- **Observed evidence:** URLhaus record 4386963 points to a JavaScript file hosted on GitHub raw content infrastructure. Its source-reported tags include DEVPOPPER, PolinRider, GitHub and JavaScript.
- **External research:** Public research describes PolinRider-related activity involving malicious JavaScript code placed in GitHub repositories.
- **Assessment:** This activity is consistent with software supply-chain compromise through source-code manipulation.
- **Confidence:** Moderate for the contextual campaign association; not independently confirmed for the specific file.
- **Limitation:** The file was not downloaded or executed. Its contents and the repository's integrity were not independently verified.

## 3. Techniques Not Confirmed

### T1059.007 – JavaScript

A JavaScript file URL was present in the collected data. However, the available evidence does not establish that the file was executed. Therefore, JavaScript execution is not treated as an observed technique.

### T1110.001 – Password Guessing

Hajime and Mozi research discusses credential-based attacks against exposed IoT services. The collected URLhaus tags include Telnet-related indicators, but they do not independently demonstrate password-guessing activity by the specific indicators in this dataset.

Therefore, this technique is not included as a confirmed mapping.

## 4. Coverage and Limitations

- One contextual ATT&CK technique association is documented.
- The mapping is based on public threat intelligence, not endpoint telemetry.
- No execution logs, authentication logs, network-flow records or malware samples were analyzed.
- No direct adversary attribution is established.
- Family-level behaviour must not be interpreted as behaviour observed from every indicator.

## 5. MITRE ATT&CK References

1. T1195 – Supply Chain Compromise  
   https://attack.mitre.org/techniques/T1195/

2. T1195.002 – Compromise Software Supply Chain  
   https://attack.mitre.org/techniques/T1195/002/

3. T1195.001 – Compromise Software Dependencies and Development Tools  
   https://attack.mitre.org/techniques/T1195/001/

4. T1059.007 – JavaScript  
   https://attack.mitre.org/techniques/T1059/007/

5. T1110.001 – Password Guessing  
   https://attack.mitre.org/techniques/T1110/001/