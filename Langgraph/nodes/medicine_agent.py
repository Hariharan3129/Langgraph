from config.llm import llm

def medicine_agent(state):

    question = state["question"]

    prompt = f"""
Provide medicine information.

Question:
{question}

Explain dosage, use and precautions.
"""

    result = llm.invoke(prompt)

    return {"answer": result.content}