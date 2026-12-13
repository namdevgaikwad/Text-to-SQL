import streamlit as st
from text_to_sql import get_database_schema, generate_sql, execute_sql


# ----------------------------------
# 1. Page Configuration
# ----------------------------------

st.set_page_config(
    page_title="Text-to-SQL | AI Assistant",
    page_icon="🤖",
    layout="wide"
)


# ----------------------------------
# 2. Custom Styling
# ----------------------------------

st.markdown("""
<style>

.main-title {
    font-size: 35px;
    font-weight: 700;
}

.subtitle {
    color: gray;
    font-size: 16px;
}

</style>
""", unsafe_allow_html=True)


# ----------------------------------
# 3. Sidebar
# ----------------------------------

with st.sidebar:

    st.title("🤖 Text-to-SQL")

    st.caption("Powered by Ollama + Qwen3:4B")

    st.divider()

    st.subheader("Database Information")

    st.success("SQLite Connected")

    st.write("Database: company.db")

    st.write("Tables:")

    st.markdown("""
    - customers
    - products
    - orders
    """)

    st.divider()

    st.subheader("AI Model")

    st.info("Qwen3:4B (Local LLM)")

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# ----------------------------------
# 4. Main Interface
# ----------------------------------

st.markdown(
    '<div class="main-title">AI Database Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Ask questions about your database using natural language.</div>',
    unsafe_allow_html=True
)

st.divider()


# ----------------------------------
# 5. Initialize Chat History
# ----------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# ----------------------------------
# 6. Display Previous Messages
# ----------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])

        if message["role"] == "assistant":

            if message.get("sql"):
                st.subheader("Generated SQL")
                st.code(message["sql"], language="sql")

            if message.get("columns") is not None:

                if message["rows"]:

                    st.subheader("Query Results")

                    data = [
                        dict(zip(message["columns"], row))
                        for row in message["rows"]
                    ]

                    st.dataframe(data, use_container_width=True)

                    st.caption(
                        f"Total rows returned: {len(message['rows'])}"
                    )

                else:
                    st.info("Query executed successfully. No records found.")

            if message.get("error"):
                st.error(message["error"])


# ----------------------------------
# 7. Chat Input
# ----------------------------------

question = st.chat_input("Ask something about your database...")


# ----------------------------------
# 8. Process User Question
# ----------------------------------

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):

        try:

            with st.spinner("Qwen3 is generating SQL..."):

                schema = get_database_schema()

                sql_query = generate_sql(question, schema)

            st.subheader("Generated SQL")

            st.code(sql_query, language="sql")

            with st.spinner("Executing SQL query..."):

                columns, results = execute_sql(sql_query)

            if results:

                st.subheader("Query Results")

                data = [
                    dict(zip(columns, row))
                    for row in results
                ]

                st.dataframe(data, use_container_width=True)

                st.caption(f"Total rows returned: {len(results)}")

            else:

                st.info("Query executed successfully. No records found.")

            # Save assistant response

            st.session_state.messages.append({
                "role": "assistant",
                "content": "Here are your database results.",
                "sql": sql_query,
                "columns": columns,
                "rows": results
            })

        except Exception as error:

            error_message = str(error)

            st.error(f"Something went wrong: {error_message}")

            st.session_state.messages.append({
                "role": "assistant",
                "content": "I encountered an error while processing your question.",
                "error": error_message
            })