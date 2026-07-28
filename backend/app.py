import streamlit as st

from backend.pdf_loader import PDFLoader
from backend.text_splitter import ResumeSplitter
from backend.vector_store import ResumeVectorStore

st.set_page_config(page_title="CareerGPT")

st.title("🤖 CareerGPT")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

if uploaded_file:

    loader = PDFLoader(uploaded_file)
    resume = loader.load()

    splitter = ResumeSplitter()
    chunks = splitter.split(resume)

    st.success("Resume Loaded Successfully ✅")
    st.write(f"Number of Chunks: {len(chunks)}")

    try:

        vector_store = ResumeVectorStore()

        vector_store.add_documents(chunks)

        retriever = vector_store.get_retriever()

        st.success("✅ Retriever Created")

        docs = retriever.invoke("Python")

        st.success("✅ Retrieval Successful")

        st.subheader("Retrieved Chunks")

        for i, doc in enumerate(docs):
            st.markdown(f"### Result {i+1}")
            st.write(doc.page_content)

    except Exception as e:

        st.error("Retriever Error")
        st.exception(e)

    st.subheader("Resume Chunks")

    for i, chunk in enumerate(chunks):

        with st.expander(f"Chunk {i+1}"):

            st.write(chunk)

    st.text_area(
        "Extracted Resume",
        resume,
        height=400
    )