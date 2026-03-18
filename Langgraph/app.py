import streamlit as st
from agent import app

st.set_page_config(
    page_title="Medical AI Assistant",
    page_icon="🩺",
    layout="wide"
)

# Sidebar
st.sidebar.title("🩺 Medical AI Assistant")
st.sidebar.markdown("""
Ask anything about:

• Symptoms  
• Diseases  
• Medicines  
• Treatments  
• Health tips  
""")

# Title
st.title("🩺 Medical AI Assistant")

# Chat memory
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! 😊 I'm your AI medical assistant. How can I help you today?"
        }
    ]

# Display messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input
user_input = st.chat_input("Type your medical question...")

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        placeholder = st.empty()
        placeholder.markdown("⏳ Thinking...")

        try:
            result = app.invoke({
                "question": user_input,
                "history": st.session_state.messages
            })

            full_response = result.get("answer", "Sorry, something went wrong.")

        except Exception as e:
            full_response = "⚠️ Error occurred. Please try again."

        # Typing effect
        output = ""
        for word in full_response.split():
            output += word + " "
            placeholder.markdown(output)

        placeholder.markdown(output)

    st.session_state.messages.append({
        "role": "assistant",
        "content": full_response
    })