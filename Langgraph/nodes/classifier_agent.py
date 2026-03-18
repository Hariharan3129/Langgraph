from config.llm import llm

def classifier_agent(state):

    question = state["question"]

    prompt = f"""
Classify this message into one category:

casual
medical
nonmedical

Examples:
Hi → casual
Hello → casual

What is fever → medical
Symptoms of dengue → medical

Who is Elon Musk → nonmedical
Tell me a movie → nonmedical

Message:
{question}

Return ONLY one word: casual or medical or nonmedical
"""

    result = llm.invoke(prompt)

    intent = result.content.lower().strip()

    # Safety fallback
    if intent not in ["casual", "medical", "nonmedical"]:
        intent = "medical"

    return {"intent": intent}