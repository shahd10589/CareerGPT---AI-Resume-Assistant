from langchain_huggingface import HuggingFaceEmbeddings


class ResumeEmbeddings:

    def __init__(self):

        self.embedding = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

    def get_embedding(self):

        return self.embedding