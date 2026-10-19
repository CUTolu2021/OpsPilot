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
