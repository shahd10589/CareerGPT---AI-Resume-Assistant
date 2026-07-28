from pypdf import PdfReader


class PDFLoader:

    def __init__(self, pdf_file):
        self.pdf_file = pdf_file

    def load(self):

        reader = PdfReader(self.pdf_file)

        text = ""

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:

                text += page_text + "\n"

        return text