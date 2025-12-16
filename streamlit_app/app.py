# streamlit_app/app.py
import streamlit as st
import requests
import os
from datetime import datetime

# Rasa server URL
RASA_URL = os.environ.get("RASA_URL", "http://localhost:5005/webhooks/rest/webhook")

st.set_page_config(page_title="Acme Support Chat", page_icon="💬")
st.title("Acme Support — Chat 💬")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"from": "bot", "text": "Hi! I'm HelpBot. How can I help you today?", "time": datetime.now().strftime("%H:%M")}
    ]
if "input_text" not in st.session_state:
    st.session_state.input_text = ""

# Container for chat messages
chat_container = st.container()

# Display messages with WhatsApp-style bubbles
# Display messages with WhatsApp-style bubbles
def display_messages():
    with chat_container:
        for msg in st.session_state.messages:
            time = msg.get("time", "")
            if msg["from"] == "bot":
                st.markdown(f"""
                    <div style="
                        background-color: #e1f5fe;
                        color: black;
                        padding: 12px;
                        border-radius: 15px;
                        margin: 5px 0;
                        width: fit-content;
                        max-width: 70%;
                        text-align: left;
                        font-family: Arial, sans-serif;
                    ">
                        <b>🤖 Bot:</b> {msg['text']}<br>
                        <span style='font-size:10px;color:gray;'>{time}</span>
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                    <div style="
                        background-color: #c8e6c9;
                        color: black;
                        padding: 12px;
                        border-radius: 15px;
                        margin: 5px 0;
                        width: fit-content;
                        max-width: 70%;
                        text-align: right;
                        margin-left: auto;
                        font-family: Arial, sans-serif;
                    ">
                        <b>🧑 You:</b> {msg['text']}<br>
                        <span style='font-size:10px;color:gray;'>{time}</span>
                    </div>
                """, unsafe_allow_html=True)
        st.markdown("<div style='height:1px'></div>", unsafe_allow_html=True)

# Function to send a message
def send_message():
    if st.session_state.input_text.strip() == "":
        return

    current_time = datetime.now().strftime("%H:%M")
    
    # Add user message
    st.session_state.messages.append({
        "from": "user",
        "text": st.session_state.input_text,
        "time": current_time
    })
    
    payload = {"sender": "user", "message": st.session_state.input_text}
    try:
        r = requests.post(RASA_URL, json=payload, timeout=10)
        r.raise_for_status()
        replies = r.json()
        if not replies:
            st.session_state.messages.append({
                "from": "bot",
                "text": "Sorry, I didn't get that.",
                "time": current_time
            })
        else:
            for rply in replies:
                text = rply.get("text") or rply.get("custom", {}).get("payload", "")
                st.session_state.messages.append({
                    "from": "bot",
                    "text": text,
                    "time": current_time
                })
    except Exception as e:
        st.session_state.messages.append({
            "from": "bot",
            "text": f"Error contacting server: {e}",
            "time": current_time
        })

    # Clear input box
    st.session_state.input_text = ""
    display_messages()

# Input box and send button
st.text_input("Type your message here...", key="input_text", on_change=send_message)
st.button("Send", on_click=send_message)

# Initial message display
display_messages()
