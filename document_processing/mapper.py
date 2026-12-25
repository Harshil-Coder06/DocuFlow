#an object for mapping the information of a document
field_mapping = {
    "employee_name": "name",
    "employee_age": "age",
    "job_title": "position",
    "department_name": "department",
    "employee_email": "email"
}

#function for mapping each value to its designated key
def map_fields(extracted_field):
    mapped_field = {}
    #goes through each key, value in field_mapping and checks if a value in extracted document contins the info in mapped_field
    for destination_field,source_field in field_mapping.items():
        if source_field in extracted_field:
            mapped_field[destination_field] = extracted_field[source_field]

    return mapped_field