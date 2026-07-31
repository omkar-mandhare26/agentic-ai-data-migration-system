from agent.ai_agent import AIAgent
import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Data Migration System", page_icon="🤖", layout="wide")

st.title("🤖 AI Data Migration System")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "agent" not in st.session_state:
    st.session_state.agent = AIAgent()


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if message["role"] == "user":
            st.write(message["content"])

        else:
            st.write(message["response"])

            with st.expander("MongoDB Query"):
                st.code(message["mongodb_query"], language="python")

            if message.get("table_name"): st.info(f"MySQL Table: {message['table_name']}")

            if message.get("rows_inserted") is not None: st.success(f"Rows Inserted: {message['rows_inserted']}")

            data = message.get("data") or message.get("result")
            print("-------------data-----------")
            print(data)
            
            if data:
                df = pd.DataFrame(data)

                st.dataframe(
                    df,
                    width="stretch",
                )

prompt = st.chat_input("Ask anything...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.write(prompt)

    with st.spinner("Thinking..."):
        result = st.session_state.agent.run(prompt)
        print("\n\n----------------AI Agent Response----------------")
        print(result)

    assistant_message = {"role": "assistant", **result}

    st.session_state.messages.append(assistant_message)
    st.rerun()