from document_processing.extractor import extract_field
from document_processing.mapper import map_fields
from document_processing.validator import validate_field
from document_processing.generator import generate_document

file_path = "templates/employee.docx"


template_path = "templates/employee_template.docx"
output_path = "output/completed_employee.docx"

#extracts information
employee_data = extract_field(file_path)

#maps information
mapped_data = map_fields(employee_data)

#validates information to find missing pieces of informations
missing_fields = validate_field(mapped_data)

print("Mapped Information:")
print(mapped_data)

print("\nMissing Information")

if missing_fields:
    print(missing_fields)
else:
    print("All required fields are present")
    print(mapped_data)
    generate_document(template_path, output_path, mapped_data)

    print("Document generated successfully")


