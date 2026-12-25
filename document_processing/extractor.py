from docx import Document

#function for extracting information from Document
def extract_field(file_path):

    #loads content of document into python
    document = Document(file_path)
    field = {}

    #loops through each paragarph in document
    for paragraph in document.paragraphs:

        #retrieves text from paragarph and stores it in text
        text = paragarph.txt.strip();
        if ":" in text:
            key,value = text.split(":", 1)

            key = key.strip().lower()
            value = value.strip()

            if key and value:
                fields[key] = value

    return fields