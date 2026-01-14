import pdfplumber

def get_text_from_input(uploaded_file):

    if uploaded_file:
        text = ""
        with pdfplumber.open(uploaded_file) as pdf:
            for page in pdf.pages[:10]:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"
        return text

    return ""
