from config.llm import llm

def medical_agent(state):

    question = state["question"]

    prompt = f"""
You are a professional and friendly AI medical assistant.

Answer clearly and neatly.

Use this format:

🩺 Overview  
Explain briefly

⚠️ Symptoms  
• point  
• point  

🧬 Causes  
• point  

🛡️ Precautions  
• point  

👨‍⚕️ When to see a doctor  
Explain clearly

Question:
{question}
"""

    result = llm.invoke(prompt)

    return {"answer": result.content}