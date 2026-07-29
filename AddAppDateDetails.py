import re
from datetime import datetime


def AddAppDateAndDetails(ws2, wb, data_file):
    def validate_input(input_prompt, validation_pattern):
        while True:
            user_input = input(input_prompt)
            if re.match(validation_pattern, user_input):
                return user_input
            else:
                print("Invalid input format. Please try again.")

    current_datetime = datetime.now()
    date = current_datetime.strftime("%Y-%m-%d")
    time = current_datetime.strftime("%H:%M")

    patient_ID = validate_input("Enter patient ID: ", r'^P\d{3}$')

    # Check if the patient ID exists in the database
    last_row = ws2.max_row
    suggested_name = ""
    if last_row > 1:
        previous_patient_ID = ws2.cell(row=last_row, column=3).value  # Assuming patient ID is in column 3
        if previous_patient_ID == patient_ID:
            previous_patient_name = ws2.cell(row=last_row, column=4).value  # Assuming patient name is in column 4
            suggested_name = input(
                f"The previous patient name for ID {patient_ID} is '{previous_patient_name}'. Enter patient Name (or leave empty to use the suggestion): ")
            while suggested_name.strip() != "" and suggested_name.lower() != previous_patient_name.lower():
                print("Warning: The entered name does not match the previous name.")
                suggested_name = input("Please enter the correct patient Name: ")

    if suggested_name.strip() == "":
        patient_name = validate_input("Enter patient Name: ", r'^[a-zA-Z\s]+$')
    else:
        patient_name = suggested_name

    sickness = validate_input("Enter the sickness you are having right now: ", r'^[a-zA-Z0-9\s]+$')
    medicine = validate_input("Enter medicine: ", r'^[a-zA-Z\s]+$')
    total = float(input("Enter the total: RM"))
    next_appointment = validate_input("Do you want another appointment (yes/no): ", r'^(yes|no)$')

    appointment_date = ""
    if next_appointment.lower() == "yes":
        appointment_date = validate_input("Enter date for the next appointment (YYYY-MM-DD): ", r'^\d{4}-\d{2}-\d{2}$')
    else:
        appointment_date = "N/A"

    remarks = input("Enter any remarks: ")

    ws2.append(
        [date, time, patient_ID, patient_name, sickness, medicine, total, next_appointment, appointment_date, remarks])
    wb.save(data_file)

    print("Appointment details added successfully.")

# Example usage:
# Assuming ws2, wb, and data_file are properly defined and initialized
# AddAppDateAndDetails(ws2, wb, data_file)
