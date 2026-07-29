def print_bill(wb, ws2):
    # Prompt user for patient ID
    patient_id = input("Enter Patient ID to print bill: ")

    found = False
    total_charges = 0

    for row in ws2.iter_rows(values_only=True):
        if row[2] == patient_id:
            found = True

            # Extract relevant information from the row
            date = row[0]
            total_charges += float(row[6])  # Accumulate total charges

            # Print patient details for the first matching row
            if found:
                print("Patient Details:")
                print("Patient ID:", patient_id)
                print("Date:", date)

    if found:
        # Print the accumulated total charges for all matching rows
        print("Total Charges: RM", total_charges)
    else:
        print("Patient ID not found.")

    wb.close
    # No need to close the workbook here; handle workbook lifecycle outside this function

# Example usage:
# Assuming wb and ws2 are properly defined and initialized
# data_file = 'Hospital.xlsx'
# wb = load_workbook(data_file)
# ws2 = wb.active  # Assuming ws2 is the appropriate worksheet

# Call the function
# print_bill(wb, ws2)

# Close the workbook after all operations are completed

