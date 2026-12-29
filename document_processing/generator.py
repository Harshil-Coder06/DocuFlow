from docx import Document

def generate_document(template_path, output_path, mapped_data):
    document = Document(template_path)

    for key, value in mapped_data.items():
        placeholder = "{{" + key + "}}"

        for paragraph in document.paragraphs:
            if placeholder in paragraph.text:
                paragraph.text = paragraph.text.replace(placeholder, value)

    document.save(output_path)

    