import csv
from datetime import datetime 
print("SOAR Incident Response System")
with open("splunk_alerts.csv", encoding="utf-8-sig") as file:
    alerts = csv.DictReader(file)
    for alert in alerts:
        source_ip = alert["source_ip"]
        username = alert["username"]
        failed_attempts = int(alert["failed_attempts"])
        if failed_attempts >= 5:
            report = (
                f"Time: {datetime.now()}\n"
                f"Event Time: {alert['_time']}\n"
                f"Incident: Potential Brute Force\n"
                f"Source IP: {source_ip}\n"
                f"Username: {username}\n"
                f"Failed Attempts: {failed_attempts}\n"
                "Severity: HIGH\n"
                "Action: simulated IP Blocking\n"
                "Status: simulated containment\n"
                "------------------------\n"
            )
            print(report)
            with open("incident_report.txt", "a") as log:
                log.write(report)
            print("Incident Report Generated successfully")
            