import re

def AddPatient(ws1, wb, data_file):
    def validate_input(input_prompt, pattern):
        while True:
            user_input = input(input_prompt)
            if re.match(pattern, user_input):
                return user_input
            else:
                print("Invalid input format. Please try again.")

    ID = validate_input("Enter patient ID (e.g., P001): ", r'^P\d{3}$')
    name = validate_input("Enter patient name: ", r'^[a-zA-Z\s]+$')
    address = validate_input("Enter patient address, city, state, zipcode: ", r'^[\w\s,.]+$')
    phone_number = validate_input("Enter patient phone number (XXX-XXX-XXXX): ", r'^\d{3}-\d{3}-\d{4}$')
    emergency_name = validate_input("Enter emergency name: ", r'^[a-zA-Z\s]+$')
    emergency_contact = validate_input("Enter emergency contact: ", r'^\d{3}-\d{3}-\d{4}$')
    allergic_med = validate_input("Enter if you have allergic to medicine (Y/N): ", r'^[YyNn]$')
    history_sick = validate_input("Enter your history of sickness: ", r'^[\w\s]+$')

    ws1.append([ID, name, address, phone_number, emergency_name, emergency_contact, allergic_med, history_sick])
    wb.save(data_file)
    print("Patient details added successfully.")

# Example usage:
# Assuming ws1, wb, and data_file are properly defined and initialized
# AddPatient(ws1, wb, data_file)