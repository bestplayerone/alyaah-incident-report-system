def incident_report(status, incident_type, priority_level, description, evidence):
    
    if incident_type not in ["Lost ID", "Room issue", "Lab Equipment Damage", "Bullying"]:
        print("\nUnsupported incident type. Please choose from the provided options.\n")
        return None
    if len(description) > 200:
        print("\nDescription exceeds the maximum length of 200 characters. Please provide a shorter description.\n")
        return None
    
    report = {
        "status": status,
        "incident_type": incident_type,
        "priority_level": priority_level,
        "description": description,
        "evidence": evidence
    }
    return report

incident_reports = []

while True:
    print(" === STUDENT INCIDENT REPORT MANAGEMENT SYSTEM ===")
    print("1. Submit a new incident report")
    print("2. View submitted incident reports")
    print("3. Update the status of an incident report")
    print("4. View report count by status")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        print(" === SUBMIT NEW REPORT === ")
        status = input("Enter the reporters name: ")
        incident_type = input("Enter the type of incident (e.g., 'Lost ID', 'Room issue', 'Lab Equipment Damage', 'Bullying'): ")
        priority_level = input("Enter the priority level (e.g., 'Low', 'Medium', 'High'): ")
        description = input("Enter a brief description of the incident: ")
        evidence = input("Enter any evidence related to the incident (e.g., photos, documents): ")

        report = incident_report(status, incident_type, priority_level, description, evidence)
        if report:
            incident_reports.append(report)
        print("Incident report submitted successfully.\n")
        report_id = len(incident_reports) + 1
        print(f"Assigned Report ID: {report_id}")
        status = "Ongoing"
        current_status = status
        print(f"Current Status: {current_status}\n")

    if choice == "2":
        print(" === VIEW SUBMITTED REPORTS === ")
        if not incident_reports:
            print("No incident reports submitted yet.\n")
        else:
            for id, report in enumerate(incident_reports, start=1):
                print(f"Report ID: {id}")
                print(f"Reporter: {report['status']}")
                print(f"Incident Type: {report['incident_type']}")
                print(f"Priority Level: {report['priority_level']}")
                print(f"Description: {report['description']}")
                print(f"Evidence: {report['evidence']}\n")
    if choice == "3":
        print(" === UPDATE REPORT STATUS === ")
        report_id = int(input("Enter the Report ID to update: "))
        if 1 <= report_id <= len(incident_reports):
            new_status = input("Enter the new status (e.g., 'Ongoing', 'Resolved', 'Closed'): ")
            incident_reports[report_id - 1]["status"] = new_status
            print(f"Report ID {report_id} status updated to '{new_status}'.\n")
        else:
            print("Invalid Report ID.\n")

    if choice == "4":
        print(" === REPORT COUNT BY STATUS === ")
        status_count = {}
        for report in incident_reports:
            status = report["status"]
            if status in status_count:
                status_count[status] += 1
            else:
                status_count[status] = 1

        if not status_count:
            print("No incident reports submitted yet.\n")
        else:
            for status, count in status_count.items():
                print(f"Status: {status}, Count: {count}")
            print()

    if choice == "5":
        print("Exiting the Incident Report Management System. Goodbye!")
        break