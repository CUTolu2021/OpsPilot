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

print("Total incidents:",len(incidents))
print("Second incident service:",incidents[1]["service"])
print("First incident message:",incidents[0]["message"])
incidents[1]["resolved"] = True
incidents.append({"id": 303,
        "service": "Slack",
        "message": "Invalid API token",
        "severity": "High",
        "resolved": False,})
print("Updated total incidents:",len(incidents))
print(incidents[1])