import streamlit as st
from utils.extractor import extract_text_from_pdf, extract_text_from_image
from utils.generator import generate_response as get_summary

st.set_page_config(page_title="DocuSummarizer", page_icon="📝", layout="wide")

st.title("📝 Document Summarizer")
st.write("Upload a **PDF** or **Image**, choose summary length, and get a concise summary powered by Gemini AI.")

uploaded_file = st.file_uploader(
    "📂 Upload PDF or Image", type=["pdf", "png", "jpg", "jpeg", "tiff"]
)

length_option = st.radio(
    "📏 Choose Summary Length", ["small", "medium", "large"], horizontal=True
)

if st.button("🚀 Summarize"):
    if uploaded_file:
        file_ext = uploaded_file.name.split(".")[-1].lower()
        file_bytes = uploaded_file.getvalue()

        with st.spinner("📖 Extracting text..."):
            if file_ext == "pdf":
                extracted_text = extract_text_from_pdf(file_bytes)
            else:
                extracted_text = extract_text_from_image(file_bytes)

        if not extracted_text.strip():
            st.error("❌ No text could be extracted. Try another file.")
        else:
            with st.spinner("🤖 Summarizing with Gemini..."):
                result = get_summary(extracted_text, length_option)

            if "error" in result:
                st.error(result["error"])
            else:
                summary = result["generated_text"]
                st.markdown(
                    f"""
                    <div style="
                        background-color:#f8f9fa;
                        padding:1em;
                        border-radius:12px;
                        border:1px solid #ddd;
                        box-shadow: 0px 2px 8px rgba(0,0,0,0.08);
                        max-width:100%;
                        word-wrap:break-word;
                        color:#212529;
                    ">
                        <h4 style="margin-top:0;color:#212529;">📌 Generated Summary</h4>
                        <p style="font-size:1rem;line-height:1.6;color:#212529;">{summary}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    else:
        st.warning("⚠️ Please upload a file before clicking summarize.")
