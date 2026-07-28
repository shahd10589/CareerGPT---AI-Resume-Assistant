import streamlit as st


def show_sidebar():

    with st.sidebar:

        st.title("💼 CareerGPT")

        st.markdown("---")

        if st.session_state.resume_processed:
            show_statistics()
            st.success("✅ Resume Loaded")
        else:
            st.warning("⚠️ No Resume Loaded")

        st.markdown("### 🤖 AI Model")
        st.write("Gemini 3.6 Flash")

        st.markdown("### 🗂 Vector Database")
        st.write("ChromaDB")

        st.markdown("---")

       
        # Clear Chat
        if st.button(
            "🗑 Clear Chat",
            use_container_width=True
        ):
            st.session_state.messages = []
            st.rerun()

        st.markdown("---")

        st.caption("CareerGPT v2")
        st.caption("Powered by Gemini + LangChain")


def show_statistics():

    if not st.session_state.resume_processed:
        return

    pages = st.session_state.get("pages", 0)
    words = st.session_state.get("words", 0)
    chunks = st.session_state.get("chunks", 0)
    score = st.session_state.get("ats_score", "-")

    st.subheader("📊 Resume Statistics")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("📄 Pages", pages)
    c2.metric("📝 Words", words)
    c3.metric("🧩 Chunks", chunks)
    c4.metric("⭐ ATS", score)