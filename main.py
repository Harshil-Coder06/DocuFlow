from document_processing.extractor import extract_field

file_path = "templates/employee.docx"

employee_data = extract_field(file_path)

print(employee_data)