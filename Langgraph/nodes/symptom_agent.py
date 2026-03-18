from config.llm import llm

def symptom_agent(state):

    question = state["question"]

    prompt = f"""
You are a medical symptom expert.

Answer this question clearly.

Question:
{question}
"""

    result = llm.invoke(prompt)

    return {"answer": result.content}