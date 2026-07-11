import streamlit as st
import google.generativeai as genai

# Configure Gemini API
genai.configure(api_key="AQ.Ab8RN6IpduSLtmM5abQjs9FplknrnTLAsYg2zqcB3y2t0jJqQw")

# Load Gemini model
model = genai.GenerativeModel("gemini-1.5-flash")

# Page Title
st.title("🤖 The Memory Vault (Stateful Chatbot)")
st.write("Welcome! This chatbot remembers your conversation.")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if user_message := st.chat_input("Say something..."):

    # Save and display user message
    st.session_state.messages.append(
        {"role": "user", "content": user_message}
    )

    with st.chat_message("user"):
        st.markdown(user_message)

    # Create conversation history
    history = ""
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            history += f"User: {msg['content']}\n"
        else:
            history += f"Assistant: {msg['content']}\n"

    # Generate AI response
    response = model.generate_content(history)
    ai_reply = response.text

    # Display AI response
    with st.chat_message("assistant"):
        st.markdown(ai_reply)

    # Save AI response
    st.session_state.messages.append(
        {"role": "assistant", "content": ai_reply}
    )