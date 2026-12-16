# Automated-incident-response-SOAR
## Project overview
Automated incident response lab using Splunk SIEM, Python, CSV-based alert processing, severity classification, simulated contained and automated incident reporting.
## Tools and Technologies
- Splunk enterprise
- Python
- Visual Studio Code
- Windows 11
- CSV Data Proccessing
- GitHub
## Project Objectives
- Detect potential brute force attacks
- process Splunk detection results
- Automate incident classification
- Assign incident severity
- simulate malicious IP blocking
- Generate automated incident reports
## Architecture 
Security logs -> Splunk SIEM -> CSV Export -> Pyhton Playbook -> Simulated Response -> Incident Report
## Splunk Detection Query
```spl
source="Splunk_login_logs_csv" status="failed"
| bin _time span=1m
| stats count AS failed_attempts by _time, source_ip, username
| where failed_attempts >= 5
```
## Detection Results 
| Parameter | Result |
|---|---|
| Incident | Potential Brute Force | 
| Source IP | 192.168.1.10 |
|Username | admin |
| Failed attempts | 5 | 
| Severity | HIGH | 
| Response | Simulated IP Blocking | 
## MITRE ATT&CK Mapping 
- Technique: T1110 - Brute Force
- Tactic: Credential Access
## Project files
- incident_response
- splunk_alerts.csv
- incident_report.txt
## How to Run
```bash
python incident_response.py
```
## Skills Demonstrated
- SOC Operationas
- SIEM Alert Analysis
- security automation
- incident response
- python scripting
- threat detection
- incident documentation
## Lab Limitations 
This education lab uses manually export Splunk CSV results. Response processing and reporting  are automated, while IP  blocking and containment are simulated. no live API or firewall integration is implemented .
## Conclusion
Successfully developed and tested a python-based incident response workflow using Splunk detection results.
## Auther
| NOVA Cipher
