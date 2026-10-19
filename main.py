import json
from reporting import generate_report

if __name__ == "__main__":
    with open("incidents.json","r",encoding="utf-8") as file:
        loaded_incidents = json.load(file)

    generate_report(loaded_incidents, "OPSPILOT INCIDENT REPORT")
