from backend.rag_chain import ResumeRAG

rag = ResumeRAG()

question = "What programming languages does the candidate know?"

answer = rag.ask(question)

print(answer)