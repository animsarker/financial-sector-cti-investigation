
# DEVPOPPER / PolinRider-Related IOC Investigation

## 1. Investigation Overview

Source: URLhaus
Collection date: 29 December 2026
Indicators investigated: 1
Threat category: malware_download

## 2. Observed Indicator

URLhaus ID: 4386963

Host: raw[.]githubusercontent[.]com

Repository path:
Asadullah730/SmartNotes/refs/heads/main/server/config/db.js

Observed tags:
- DEVPOPPER
- github
- js
- PolinRider
- TxDataHiding

## 3. Technical Assessment

The indicator points to a JavaScript file hosted through GitHub's raw content infrastructure.

Its URLhaus tags associate it with DEVPOPPER and PolinRider-related threat intelligence.

Public research describes PolinRider as a software supply-chain campaign involving malicious JavaScript loaders inserted into legitimate GitHub repositories.

Research also documents connections between this activity and DEV#POPPER malware payloads.

This makes the indicator relevant to developer supply-chain security.

## 4. External Research References

1. OpenSourceMalware:
   PolinRider: DPRK Threat Actor Implants Malware in Hundreds of GitHub Repos
   https://github.com/OpenSourceMalware/PolinRider

2. Socket:
   PolinRider: North Korea-Linked Supply Chain Campaign
   https://socket.dev/blog/polinrider-north-korea-linked-supply-chain-campaign-expands

3. Cloud Security Alliance:
   PolinRider GitHub Repository Poisoning Research
   https://labs.cloudsecurityalliance.org/

## 5. Assessment and Confidence

Assessment:
The URLhaus tags associate this indicator with DEVPOPPER
and PolinRider-related activity.

Confidence:
Moderate for the source-tag association.
The specific file's malicious content has not been independently verified.

Limitations:
- The JavaScript file was not downloaded or executed.
- The repository was not independently confirmed as compromised.
- No payload hash or behavioral analysis was performed.
- No attribution was independently established.

## 6. Defensive Relevance

- Review dependencies and third-party repositories before use.
- Inspect unexpected changes to JavaScript configuration files.
- Monitor suspicious GitHub repository modifications.
- Use dependency scanning and software composition analysis.
- Protect GitHub tokens and developer credentials.
- Review CI/CD pipelines for unauthorized code execution.
