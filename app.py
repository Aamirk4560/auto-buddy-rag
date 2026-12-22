import io

import streamlit as st
from pypdf.errors import PyPdfError

from llm import LLMError
from rag import answer, build_store, cite, read_pdf

SYSTEM_PROMPT = (
    "You are Auto Buddy, an assistant for car problems. Answer using only the manual excerpts "
    "provided and mention the pages you used. If they do not cover the problem, say so. "
    "Warn the driver clearly when a problem makes the car unsafe to drive."
)

st.set_page_config(page_title="Auto Buddy", page_icon="🚗")
st.title("🚗 Auto Buddy")
st.write("Upload your car's manual and describe a problem to get an answer based on the manual.")


@st.cache_resource(max_entries=5, show_spinner="Reading the manuals...")
def load_store(files: tuple[tuple[str, bytes], ...]):
    return build_store([chunk for name, content in files for chunk in read_pdf(io.BytesIO(content), name)])


uploaded = st.file_uploader("Car manuals (PDF)", type="pdf", accept_multiple_files=True)
if not uploaded:
    st.stop()

try:
    store = load_store(tuple((file.name, file.getvalue()) for file in uploaded))
except (PyPdfError, ValueError) as error:
    st.error(f"The upload could not be used. {error}")
    st.stop()

with st.form("problem"):
    problem = st.text_area("The issue with my car is:")
    submitted = st.form_submit_button("Get help", type="primary")

if submitted and problem.strip():
    try:
        with st.spinner("Checking the manual..."):
            text, sources = answer(problem, store, SYSTEM_PROMPT)
    except LLMError as error:
        st.error(str(error))
    else:
        st.markdown(text)
        with st.expander("Manual sections used"):
            for source in sources:
                st.markdown(f"**{cite(source)}**")
                st.text(source.page_content)
