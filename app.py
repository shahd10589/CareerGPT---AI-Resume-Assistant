import streamlit as st

from backend.pdf_loader import PDFLoader
from backend.text_splitter import ResumeSplitter
from backend.vector_store import ResumeVectorStore
from backend.rag_chain import ResumeRAG
from backend.ats_analyzer import ATSAnalyzer
from backend.ui import show_sidebar, show_statistics
from backend.job_matcher import JobMatcher

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="CareerGPT",
    page_icon="💼",
    layout="wide"
)

# --------------------------------------------------
# Session State
# --------------------------------------------------

defaults = {
    "resume_processed": False,
    "messages": [],
    "resume_text": "",
    "ats_result": None,
    "pages": 0,
    "words": 0,
    "chunks": 0,
    "ats_score": "-",
    "run_ats": False,
    "job_match_result": None,
    "job_description": "",
}

for key, value in defaults.items():

    if key not in st.session_state:
        st.session_state[key] = value

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

show_sidebar()

# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("💼 CareerGPT")
st.caption("AI-Powered Resume Assistant using Gemini + LangChain")

if st.session_state.resume_processed:
    show_statistics()

# --------------------------------------------------
# Upload Resume
# --------------------------------------------------

if not st.session_state.resume_processed:

    uploaded_file = st.file_uploader(
        "Upload your Resume (PDF)",
        type=["pdf"]
    )

    if uploaded_file:

     if st.button(
        "📄 Process Resume",
        use_container_width=True
    ):

        with st.spinner("Processing Resume..."):

            # Load Resume
            loader = PDFLoader(uploaded_file)
            text = loader.load()

            st.session_state.resume_text = text

            # Split Resume
            splitter = ResumeSplitter()
            chunks = splitter.split(text)

            # Statistics
            st.session_state.pages = text.count("\f") + 1
            st.session_state.words = len(text.split())
            st.session_state.chunks = len(chunks)

            # Vector Database
            vector_db = ResumeVectorStore()
            vector_db.clear_database()
            vector_db.add_documents(chunks)

            # ATS Analysis
            analyzer = ATSAnalyzer()

            st.session_state.ats_result = analyzer.analyze(text)

            if isinstance(st.session_state.ats_result, dict):
                st.session_state.ats_score = (
                    st.session_state.ats_result.get("score", "-")
                )

            # Update Session State
            st.session_state.resume_processed = True
            st.session_state.messages = []

        st.success("✅ Resume processed successfully!")

        st.rerun()

    

else:

    st.success("✅ Resume Loaded Successfully")

# --------------------------------------------------
# Chat
# --------------------------------------------------

if st.session_state.resume_processed:

    st.divider()

    st.subheader("💬 Chat")

    # --------------------------
    # Quick Actions
    # --------------------------

    st.markdown("### ⚡ Quick Actions")

    question = None

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("📄 Summary", use_container_width=True):
            question = "Summarize my resume."

    with col2:
        if st.button("💻 Skills", use_container_width=True):
            question = "What are my technical skills?"

    with col3:
        if st.button("🚀 Projects", use_container_width=True):
            question = "What projects are mentioned in my resume?"

    col4, col5, col6 = st.columns(3)

    with col4:
        if st.button("🎓 Education", use_container_width=True):
            question = "Tell me about my education."

    with col5:
        if st.button("💼 Experience", use_container_width=True):
            question = "Summarize my work experience."

    with col6:
        if st.button("❓ Interview", use_container_width=True):
            question = "Generate interview questions based on my resume."

    st.divider()

    # --------------------------
    # Chat History
    # --------------------------

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # --------------------------
    # Chat Input
    # --------------------------

    typed_question = st.chat_input(
        "Ask anything about your resume..."
    )

    if typed_question:
        question = typed_question

    # --------------------------
    # Ask RAG
    # --------------------------

    if question:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        with st.chat_message("user"):
            st.markdown(question)

        rag = ResumeRAG()

        with st.spinner("Thinking..."):

            answer = rag.ask(question)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        with st.chat_message("assistant"):
            st.markdown(answer)
            # --------------------------------------------------
# ATS Report
# --------------------------------------------------

if st.session_state.ats_result:

    st.divider()

    st.subheader("📊 ATS Resume Analysis")

    result = st.session_state.ats_result

    if isinstance(result, dict):

        score = result.get("score", 0)

        # Color according to score
        if score >= 85:
            st.success(f"⭐ Excellent ATS Score: {score}/100")
        elif score >= 70:
            st.warning(f"⭐ Good ATS Score: {score}/100")
        else:
            st.error(f"⭐ Needs Improvement: {score}/100")

        st.progress(score / 100)

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("### ✅ Strengths")

            strengths = result.get("strengths", [])

            if strengths:
                for item in strengths:
                    st.success(item)
            else:
                st.info("No strengths returned.")

        with col2:

            st.markdown("### ⚠️ Weaknesses")

            weaknesses = result.get("weaknesses", [])

            if weaknesses:
                for item in weaknesses:
                    st.warning(item)
            else:
                st.info("No weaknesses returned.")

        st.markdown("### 💡 Suggestions")

        suggestions = result.get("suggestions", [])

        if suggestions:
            for item in suggestions:
                st.info(item)
        else:
            st.info("No suggestions returned.")

    else:

        st.markdown(result)
# --------------------------------------------------
# Job Description Matcher
# --------------------------------------------------

if st.session_state.resume_processed:

    st.divider()

    st.subheader("🎯 Job Description Matcher")

    job_description = st.text_area(
        "Paste the Job Description",
        height=250,
        placeholder="Paste the job description here..."
    )

    if st.button(
        "🚀 Analyze Job Match",
        use_container_width=True
    ):

        if job_description.strip() == "":

            st.warning("Please paste a job description.")

        else:

            matcher = JobMatcher()

            with st.spinner("Analyzing..."):

                result = matcher.analyze(
                    st.session_state.resume_text,
                    job_description
                )

            st.session_state.job_match_result = result
# --------------------------------------------------
# Job Match Results
# --------------------------------------------------

if st.session_state.job_match_result:

    result = st.session_state.job_match_result

    st.divider()

    st.subheader("📊 Match Result")

    score = result.get("match_score", 0)

    st.metric(
        "⭐ Match Score",
        f"{score}%"
    )

    st.progress(score / 100)

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### ✅ Matching Skills")

        for skill in result.get(
            "matching_skills",
            []
        ):
            st.success(skill)

    with col2:

        st.markdown("### ❌ Missing Skills")

        for skill in result.get(
            "missing_skills",
            []
        ):
            st.error(skill)

    st.markdown("### 💡 Recommendations")

    for item in result.get(
        "recommendations",
        []
    ):
        st.info(item)
# --------------------------------------------------
# Welcome Message
# --------------------------------------------------

if not st.session_state.resume_processed:

    st.info(
        """
👋 **Welcome to CareerGPT**

Upload your resume then click **Process Resume**.

After processing you can:

- 💬 Chat with your resume
- 📊 Analyze ATS Score
- 📄 Generate Resume Summary
- 💻 View Technical Skills
- 🚀 Review Projects
- 💼 Get Interview Questions
"""
    )

# --------------------------------------------------
# Footer
# --------------------------------------------------

st.divider()

st.caption(
    "💼 CareerGPT v2 | Powered by Streamlit • LangChain • Gemini • ChromaDB"
)