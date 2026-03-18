from config.llm import llm

def router_agent(state):

    question = state["question"]

    prompt = f"""
Classify this medical question.

Categories:
symptom
disease
medicine

Question:
{question}

Return only one word.
"""

    result = llm.invoke(prompt)

    route = result.content.lower().strip()

    return {"route": route}