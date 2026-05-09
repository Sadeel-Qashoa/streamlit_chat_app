import streamlit as st
 
st.title("Simple Chat App")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

def get_reply(text):
    text = text.lower()
    if "hello" in text or "hi" in text:
        return "Hello! How can I assist you today?"
    elif "how are you" in text:
        return "I'm doing great! Thanks for asking"
    elif "what's your name" in text:
        return "I'm a simple chat app created with Streamlit."
    elif "help" in text:
        return "Sure! What do you need help with?"
    elif "bye" in text:
        return "Goodbye! Have a great day!"
    else:
        return "I'm not sure how to respond to that. Can you please clarify?"


user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append(
        {"role": "user",
         "content": user_input})
    
    with st.chat_message("user"):
        st.write(user_input)
    
    assistant_reply = get_reply(user_input)
    st.session_state.messages.append({
        "role": "assistant",
        "content": assistant_reply
    })
    with st.chat_message("assistant"):
        st.write(assistant_reply)

