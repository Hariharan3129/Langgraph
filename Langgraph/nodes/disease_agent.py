from config.llm import llm

def disease_agent(state):

    question = state["question"]

    prompt = f"""
Explain the disease clearly.

Question:
{question}

Include:
- causes
- symptoms
- prevention
"""

    result = llm.invoke(prompt)

    return {"answer": result.content}