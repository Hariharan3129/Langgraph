from config.llm import llm

def guard_agent(state):

    question = state["question"]

    prompt = f"""
Check if this question is medical related.

Question: {question}

Answer YES or NO.
"""

    result = llm.invoke(prompt)

    allowed = "YES" in result.content.upper()

    return {"allowed": allowed} 