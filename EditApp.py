import re
def EditAppointment(ws2, wb, data_file):
    def validate_input(input_prompt, validation_pattern):
        while True:
            user_input = input(input_prompt)
            if re.match(validation_pattern, user_input):
                return user_input
            else:
                print("Invalid input format. Please try again.")
    patient_id = input("Enter the ID of the patient you want to edit: ")

    for row in ws2.iter_rows(values_only=True):
        if row[2] == patient_id:  # Assuming ID is in the first column
            row_list = list(row)  # Convert tuple to list for modification

            # Print existing details
            print("Existing Details:")
            print("Patient Name:", row_list[2])
            print("Patient ID:", row_list[3])
            print("Sickness:", row_list[4])
            print("Medicine:", row_list[5])
            print("Total:", row_list[6])
            print("Next appointment:", row_list[7])
            print("Next appointment date:", row_list[8])
            print("Remarks:", row_list[9])



            # Update details
            row_list[2] = validate_input("Enter patient ID: ", r'^P\d{3}$')
            row_list[3] = validate_input("Enter patient name: ", r'^[a-zA-Z\s]+$')
            row_list[4] = validate_input("Enter the sickness you are having right now: ", r'^[a-zA-Z\s]+$')
            row_list[5] = validate_input("Enter medicine: ", r'^[a-zA-Z\s]+$')
            row_list[6] = float(input("Enter the total: RM"))
            row_list[7] = validate_input("Do you want another appointment (yes/no): ", r'^(yes|no)$')
            if row_list[7].lower() == "yes":
                row_list[8] = validate_input("Enter date for the next appointment (YYYY-MM-DD): ", r'^\d{4}-\d{2}-\d{2}$')
            else:
                row_list[7] = ""  # Set appointment_date to empty string if user chooses "No"
            row_list[9] = input("Enter new remarks: ")

            # Update the original tuple with the modified list
            ws2.append(row_list)

            # Save the updated workbook
            wb.save(data_file)
            print("Patient details updated successfully.")
            return

    print("Patient ID not found. Please try again.")