import warnings
from openpyxl import load_workbook
import CreateData
import EditData
import DeleteData
import AddAppDateDetails
import PrintBill
import EditApp
import GenerateReport

# Define column names for reading Excel data
column = ['Date', 'Time', 'Patient ID', 'Patient Name', 'Sickness', 'Medicine', 'Total', 'Next Appointment (Yes/No)', 'Appointment Date', 'Remarks']

def menu(wb, ws1, ws2, data_file):
    while True:
        print("\n===== Menu Options =====")
        print("001: Create new patient account")
        print("002: Edit patient account")
        print("003: Delete patient account")
        print("004: Add appointment date and treatment detail")
        print("005: Edit appointment date and treatment detail")
        print("006: Print bill for patient")
        print("007: Generate Report for each month")
        print("008: Exit System\n")

        menu_choose = input("Enter code: ")

        if menu_choose == "001":
            CreateData.AddPatient(ws1, wb, data_file)
        elif menu_choose == "002":
            EditData.EditPatient(ws1, wb, data_file)
        elif menu_choose == "003":
            DeleteData.DeletePatient(ws1, wb, data_file)
        elif menu_choose == "004":
            AddAppDateDetails.AddAppDateAndDetails(ws2, wb, data_file)
        elif menu_choose == "005":
            EditApp.EditAppointment(ws2, wb, data_file)
        elif menu_choose == "006":
            PrintBill.print_bill(wb, ws2)
        elif menu_choose == "007":
            GenerateReport.generate_report(data_file)
        elif menu_choose == "008":
            print("Exiting System.")
            wb.save(data_file)  # Save workbook before exiting
            break
        else:
            print("Invalid code. Please try again.")

def main():
    # Filter and ignore UserWarning from openpyxl module
    warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')

    # Specify the full path to the Excel file
    data_file = r'Hospital.xlsx'

    try:
        # Load the workbook and specify worksheets
        wb = load_workbook(data_file)
        ws1 = wb['MasterList']
        ws2 = wb['Treatment_Detail']

        # Call the menu function to start the program
        menu(wb, ws1, ws2, data_file)

    except FileNotFoundError:
        print(f"Error: Excel file '{data_file}' not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()  # Call the main function to execute the program
