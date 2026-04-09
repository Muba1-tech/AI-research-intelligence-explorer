import streamlit as st
from fetcher import fetch_papers
from llm_engine import summarize
from vector_store import VectorDB
from report_generator import generate_pdf

st.set_page_config(layout="wide")
st.title("🚀 AI Research Intelligence Explorer")

# Init DB
if "db" not in st.session_state:
    st.session_state.db = VectorDB()

# Inputs
query = st.text_input("Enter Topic", "AI")
num = st.number_input("Number of Papers", min_value=5, max_value=200, value=20)

# Fetch
if st.button("Fetch Papers"):
    with st.spinner("Fetching papers..."):
        papers = fetch_papers(query, num)
        if papers:
            st.session_state.papers = papers
            st.session_state.db.add(papers)
            st.success(f"Fetched {len(papers)} papers!")
        else:
            st.warning("No papers found. Try a different query.")

# Display
if "papers" in st.session_state:
    papers = st.session_state.papers
    for i, p in enumerate(papers):
        st.subheader(p["title"])
        st.caption(f"📅 Published: **{p['published'][:10]}** | 👥 Authors: {', '.join(p['authors'])}")

        if st.button(f"Summarize: {p['title'][:30]}...", key=f"summarize_{i}"):
            st.write_stream(summarize(p["summary"]))

        st.markdown(p["link"])
        st.markdown("---")

# Semantic Search
st.subheader("🔍 Semantic Search")
search_query = st.text_input("Search inside papers")

if st.button("Search"):
    if "papers" not in st.session_state or not st.session_state.papers:
        st.warning("Please fetch papers first before searching.")
    elif search_query:
        with st.spinner("Searching..."):
            results = st.session_state.db.search(search_query)
            if results:
                for r in results:
                    st.write("📄", r["title"])
            else:
                st.info("No results found.")
    else:
        st.warning("Please enter a search query.")

# PDF
if st.button("Download Report"):
    if "papers" not in st.session_state or not st.session_state.papers:
        st.warning("Please fetch papers first before downloading report.")
    else:
        with st.spinner("Generating PDF..."):
            path = generate_pdf(st.session_state.papers)
            with open(path, "rb") as f:
                st.download_button("Download", f, file_name="report.pdf")
