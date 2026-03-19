import streamlit as st
from main import process_command

st.set_page_config(page_title="VANI Assistant", layout="wide")

st.title("🎤 VANI – Smart Voice Command System")

# ---------- Session ----------
if "chat" not in st.session_state:
    st.session_state.chat = []

# ---------- Input ----------
command = st.text_input("Enter Command")

if st.button("Run Command"):
    if command:
        response = process_command(command)

        # ❌ DO NOT CALL speak() HERE
        # Streamlit will freeze

        st.session_state.chat.append((command, response))

# ---------- Chat Display ----------
st.subheader("Conversation")

for user, bot in st.session_state.chat:
    st.markdown(f"🧑 **You:** {user}")
    st.markdown(f"🤖 **VANI:** {bot}")
