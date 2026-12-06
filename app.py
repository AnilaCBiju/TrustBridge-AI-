
import sys
import pandas as pd
import streamlit as st

from pathlib import Path


# ==========================================
# 1. Page configuration
# ==========================================

st.set_page_config(
    page_title="SmartSupport AI",
    page_icon="🤖",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent

sys.path.insert(0, str(BASE_DIR / "src"))

TICKET_FILE = (
    BASE_DIR / "tickets" / "support_tickets.csv"
)


# ==========================================
# 2. Load backend
# ==========================================

@st.cache_resource
def load_engine():

    from support_engine import process_query

    return process_query


process_query = load_engine()


# ==========================================
# 3. Custom styling
# ==========================================

st.markdown("""
<style>

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stSidebar"] * {
    color: #F1F5F9;
}

.stChatMessage {
    border-radius: 12px;
}

[data-testid="stMetric"] {
    border: 1px solid #64748b;
    padding: 15px;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 4. Sidebar
# ==========================================

with st.sidebar:

    st.title("🤖 SmartSupport AI")

    st.caption(
        "Intelligent Customer Support Platform"
    )

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "💬 AI Chatbot",
            "📊 Support Dashboard"
        ]
    )

    st.divider()

    st.subheader("Technology Stack")

    st.markdown("""
    - Gemini LLM
    - Retrieval-Augmented Generation
    - ChromaDB
    - Hugging Face Embeddings
    - Machine Learning Classifier
    - AI Safety Guardrails
    - Human Escalation
    """)

    st.divider()

    st.success("Backend loaded")

    st.caption("SmartShop — fictional demo company")

    if st.button("Clear Conversation",
                 use_container_width=True):

        st.session_state.messages = []
        st.rerun()


# ==========================================
# 5. Session state
# ==========================================

if "messages" not in st.session_state:

    st.session_state.messages = []


# ==========================================
# 6. Display AI response
# ==========================================

def display_response(result):

    st.markdown(result["response"])

    status = result.get("status")

    if status == "answered":
        st.success("Response passed basic validation")

    elif status == "blocked":
        st.error("Blocked by safety guardrails")

    elif status == "escalated":
        st.warning("Human assistance required")

    elif status == "out_of_scope":
        st.info("Question outside support scope")

    if result.get("intent") is not None:

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Detected Intent",
                result["intent"]
            )

        with col2:

            st.metric(
                "Intent Confidence",
                f"{result['confidence']:.2%}"
            )

        st.progress(
            float(result["confidence"])
        )

    if result.get("reason"):

        st.caption(
            f"Decision reason: {result['reason']}"
        )

    if result.get("context"):

        with st.expander(
            "View Retrieved Policy Sources"
        ):

            st.text(result["context"])

    if result.get("ticket"):

        ticket = result["ticket"]

        st.subheader("Support Ticket")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Ticket ID",
            ticket["ticket_id"]
        )

        c2.metric(
            "Priority",
            ticket["priority"]
        )

        c3.metric(
            "Status",
            ticket["status"]
        )

        st.caption(
            "Demo ticket stored locally. "
            "No real support agent has been notified."
        )


# ==========================================
# 7. Chatbot page
# ==========================================

if page == "💬 AI Chatbot":

    st.title("Customer Support Assistant")

    st.caption(
        "AI-powered support with grounded responses, "
        "safety validation and human escalation."
    )

    st.info(
        "Welcome to SmartShop! Ask me about orders, "
        "refunds, payments, accounts or shipping. "
        "Please do not enter sensitive information."
    )

    # Display previous messages

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            if message["role"] == "assistant":

                display_response(
                    message["result"]
                )

            else:

                st.markdown(message["content"])

    # Customer input

    query = st.chat_input(
        "Ask your customer support question..."
    )

    if query:

        try:

            with st.spinner(
                "SmartSupport AI is analysing your query..."
            ):

                result = process_query(query)

            # Do not retain blocked raw inputs
            # in conversation history.

            visible_query = query

            if result["status"] == "blocked":

                visible_query = (
                    "[Message blocked by safety guardrails]"
                )

            st.session_state.messages.append({
                "role": "user",
                "content": visible_query
            })

            st.session_state.messages.append({
                "role": "assistant",
                "result": result
            })

            st.rerun()

        except Exception:

            st.error(
                "The support system is temporarily "
                "unavailable. Please try again."
            )


# ==========================================
# 8. Support dashboard
# ==========================================

elif page == "📊 Support Dashboard":

    st.title("Support Analytics Dashboard")

    st.caption(
        "Monitor locally generated escalation tickets."
    )

    if TICKET_FILE.exists():

        df = pd.read_csv(TICKET_FILE)

        total = len(df)

        critical = len(
            df[df["priority"] == "Critical"]
        )

        high = len(
            df[df["priority"] == "High"]
        )

        open_tickets = len(
            df[df["status"] == "Open"]
        )

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Total Tickets", total)

        c2.metric("Critical Priority", critical)

        c3.metric("High Priority", high)

        c4.metric("Open Tickets", open_tickets)

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Tickets by Priority")

            st.bar_chart(
                df["priority"].value_counts()
            )

        with col2:

            st.subheader("Tickets by Intent")

            st.bar_chart(
                df["intent"].value_counts()
            )

        st.divider()

        st.subheader("Support Ticket Records")

        priority = st.selectbox(
            "Filter by Priority",
            [
                "All",
                "Critical",
                "High",
                "Medium",
                "Low"
            ]
        )

        filtered_df = df.copy()

        if priority != "All":

            filtered_df = filtered_df[
                filtered_df["priority"] == priority
            ]

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            label="Download Ticket Report",
            data=filtered_df.to_csv(index=False),
            file_name="support_ticket_report.csv",
            mime="text/csv"
        )

    else:

        st.info(
            "No support tickets have been generated yet."
        )
