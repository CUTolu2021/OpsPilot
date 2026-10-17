# print("================================")
# print("       OPSPILOT SYSTEM       ")
# print("================================")
# print("OpsPilot started successfully!")
# print("System status: READY")

# error_id = 101
# service = "Teamwork"
# error_message = "API timeout"
# is_resolved=False
# print("Error ID:",error_id)
# print("Service:",service)
# print("Message:",error_message)
# print("Resolved:",is_resolved)

# error_messages = ["API timeout","Rate limit exceeded","Invalid API token"]
# print("Total errors:",len(error_messages))
# print("First error:",error_messages[0])
# print("Third error:",error_messages[2])
# error_messages.append("Connection refused")
# print("Updated total errors:",len(error_messages))

# incident = {
#     "id":201,
#     "service":"Teamwork"
#     ,"message":"API timeout"
#     ,"severity":"High"
#     ,"resolved":False
# }

# print("Service:",incident["service"])
# print("Message:",incident["message"])
# incident["resolved"] = True
# incident["attempts"] = 2

# print(incident)


incidents = [
    {
        "id": 301,
        "service": "Teamwork",
        "message": "API timeout",
        "severity": "High",
        "resolved": False,
    },
    {
        "id": 302,
        "service": "Make.com",
        "message": "Rate limit exceeded",
        "severity": "Medium",
        "resolved": False,
    },
]

# print("Total incidents:", len(incidents))
# print("Second incident service:", incidents[1]["service"])
# print("First incident message:", incidents[0]["message"])
incidents[1]["resolved"] = True
incidents.append(
    {
        "id": 303,
        "service": "Slack",
        "message": "Invalid API token",
        "severity": "High",
        "resolved": False,
    }
)
# print("Updated total incidents:", len(incidents))
# print(incidents[1])


daily_incidents = [
    {
        "id": 401,
        "service": "Airtable",
        "message": "Rate limit exceeded",
        "severity": "High",
        "resolved": False,
    },
    {
        "id": 402,
        "service": "Slack",
        "message": "API timeout",
        "severity": "Medium",
        "resolved": True,
    },
]


def show_report_header(title):
    print("=====", title, "=====")


def count_incident_statuses(incident_list):
    critical_count = 0
    count = 0
    for incident in incident_list:
        if not incident["resolved"]:
            count = count + 1

            if incident["severity"] == "High":
                critical_count = critical_count + 1
    return count, critical_count


def generate_report(incident_list, title):
    show_report_header(title)
    unresolved_count, critical_count = count_incident_statuses(incident_list)
    print("Total incidents:", len(incident_list))
    print("Unresolved incidents:", unresolved_count)
    print("Critical unresolved incidents:", critical_count)
    print("====================================")


generate_report(incidents, "OPSPILOT INCIDENT REPORT")
generate_report(daily_incidents, "DAILY ERROR SUMMARY")
