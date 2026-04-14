import asyncio
import sys

# Fix for Windows event loop policy issue
if sys.platform.startswith('win'):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

import streamlit as st
from for_summary import summarize_text

st.markdown("<h1 style='text-align: center; font-size: 60px;'>SummarAize</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 12px; color: gray;'>created by Documinds</p>", unsafe_allow_html=True)

st.markdown("### Paste your text below:")

input_text = st.text_area("Input Text", height=300)

if st.button("Summarize"):
    if input_text.strip() != "":
        with st.spinner("Generating summary..."):
            result = summarize_text(input_text)
        st.markdown("### Summary Output:")
        st.text_area("Summary", value=result, height=200)
    else:
        st.warning("Please enter some text to summarize.")
