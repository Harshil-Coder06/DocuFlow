
#field for validation for mapped_field
required_field = {
    "employee_name",
    "employee_age",
    "job_title",
    "department_name",
    "employee_email"
}

#function for validating each key or checking if a key that is required exists
def validate_field(mapped_field):
    missing_field = []

    #loops through each key in required_field to check if mapped_field contains it.
    for field in required_field:
        if not mapped_field.get(field):
            missing_field.append(field)

    return missing_field