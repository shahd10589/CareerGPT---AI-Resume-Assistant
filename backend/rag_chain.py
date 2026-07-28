from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from backend.llm import CareerLLM
from backend.vector_store import ResumeVectorStore


class ResumeRAG:

    def __init__(self):

        # LLM
        self.llm = CareerLLM().get_llm()

        # Retriever
        self.retriever = ResumeVectorStore().get_retriever()

        # Prompt
        self.prompt = ChatPromptTemplate.from_template(
            """
You are an AI career assistant.

Answer ONLY using the provided resume context.

If the answer is not found inside the resume, say:
"I couldn't find that information in the resume."

Resume Context:
{context}

Question:
{question}

Answer:
"""
        )

        # Output Parser
        self.parser = StrOutputParser()

    def ask(self, question):

        # Retrieve relevant chunks
        docs = self.retriever.invoke(question)

        context = "\n\n".join(doc.page_content for doc in docs)

        # Build Prompt
        prompt = self.prompt.invoke({
            "context": context,
            "question": question
        })

        # LLM
        response = self.llm.invoke(prompt)

        return self.parser.invoke(response)