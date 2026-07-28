from langchain_chroma import Chroma

from backend.embeddings import ResumeEmbeddings


class ResumeVectorStore:

    def __init__(self):

        embedding = ResumeEmbeddings()

        self.db = Chroma(
            collection_name="resume",
            embedding_function=embedding.get_embedding(),
            persist_directory="./chroma_db"
        )

    def clear_database(self):
        """Delete all documents from the collection."""
        ids = self.db.get()["ids"]

        if ids:
            self.db.delete(ids=ids)

    def add_documents(self, documents):

        self.db.add_texts(documents)

    def get_retriever(self):

        return self.db.as_retriever(
            search_kwargs={"k": 3}
        )