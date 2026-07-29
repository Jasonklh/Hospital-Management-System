def DeletePatient(ws1, wb, data_file):
    patient_id = input("Enter the patient ID that needs to be deleted: ")
    found = False

    for row in ws1.iter_rows(min_row=2, max_row=ws1.max_row, min_col=1, max_col=1):
        for cell in row:
            if str(cell.value) == patient_id:
                patient_row = cell.row
                found = True
                break

    if found:
        print("Patient details to be deleted:")
        for cell in ws1[patient_row]:
            print(cell.value)

        confirmation = input("Are you sure you want to delete this patient? (Yes/No): ").lower()

        if confirmation == "yes":
            ws1.delete_rows(patient_row)
            wb.save(data_file)
            print(f"Patient with ID {patient_id} has been deleted successfully.")
        else:
            print("Patient deletion canceled.")
    else:
        print(f"No patient found with ID: {patient_id}.")

