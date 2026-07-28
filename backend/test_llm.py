from backend.llm import CareerLLM

llm = CareerLLM().get_llm()

response = llm.invoke("Say hello in one sentence.")

print(response.content)