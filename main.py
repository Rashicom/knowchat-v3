import streamlit as st
import time
from agents import supervisor_agent

st.header("KnowChat-V2")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# display message
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
    

if prompt := st.chat_input("what's up?"):
    with st.chat_message("user"):
        st.markdown(prompt)
        st.session_state.messages.append({"role":"user", "content":prompt})

    with st.chat_message("bot"):
        status_placeholder = st.empty()

        # pass the prompt to llm as stream
        for chunk in supervisor_agent.stream(
            {"messages": [{"role":"user","content":prompt}]},
            {"configurable": {"thread_id": "1"}},
            stream_mode="updates"
        ):
            for step, data in chunk.items():
                print(step, data)

        status_placeholder.markdown("Hello")
        st.session_state.messages.append({"role":"bot", "content":prompt})