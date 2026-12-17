import os
import re
from typing import List, Dict

import streamlit as st
from pypdf import PdfReader
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

st.set_page_config(page_title="LearnLens AI", page_icon="🔎", layout="wide")

st.markdown("""
<style>
:root { --ink:#17213b; --muted:#68738a; --violet:#6757d9; }
.block-container {max-width: 1180px; padding-top: 2rem; padding-bottom: 3rem;}
.hero {padding:2rem 2.2rem; border-radius:24px; color:white;
background:linear-gradient(115deg,#18233f 0%,#5144a8 58%,#8175ee 100%); margin-bottom:1.3rem;}
.hero h1 {font-size:2.5rem; margin:0 0 .4rem 0; color:white;}
.hero p {font-size:1.05rem; opacity:.92; margin:0;}
.pill {display:inline-block; padding:.3rem .7rem; border:1px solid #ffffff66;
border-radius:999px; font-size:.78rem; margin-bottom:.8rem;}
.source {background:#f4f2ff; border-left:4px solid #6757d9; padding:.8rem 1rem;
border-radius:8px; margin:.5rem 0; color:#222b43;}
.small-muted {color:#68738a; font-size:.88rem;}
[data-testid="stMetric"] {background:#f7f8fc; padding:1rem; border-radius:14px;}
</style>
<div class="hero">
 <div class="pill">YOUR MATERIAL • YOUR LEARNING</div>
 <h1>LearnLens AI</h1>
 <p>Understand your course material with answers you can verify.</p>
</div>
""", unsafe_allow_html=True)

def extract_pdf(uploaded_file) -> List[Dict]:
    reader = PdfReader(uploaded_file)
    pages = []
    for page_no, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        if text.strip():
            pages.append({"page": page_no, "text": text.strip()})
    return pages

def split_pages(pages: List[Dict], size: int = 1100, overlap: int = 160):
    chunks = []
    for item in pages:
        text = re.sub(r"\s+", " ", item["text"]).strip()
        start = 0
        while start < len(text):
            part = text[start:start + size]
            if part.strip():
                chunks.append({"page": item["page"], "text": part})
            start += max(1, size - overlap)
    return chunks

def retrieve(question: str, chunks: List[Dict], limit: int = 5):
    words = {w.lower() for w in re.findall(r"[A-Za-z0-9_+-]{2,}", question)}
    scored = []
    for chunk in chunks:
        body = chunk["text"].lower()
        score = sum(body.count(word) for word in words)
        if score:
            scored.append((score, chunk))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item for _, item in scored[:limit]]

def get_client():
    key = os.getenv("GEMINI_API_KEY", "").strip()
    if not key:
        return None
    return genai.Client(api_key=key)

with st.sidebar:
    st.header("Workspace")
    st.write("Upload a course PDF to create a private, source-grounded study session.")
    uploaded = st.file_uploader("Upload PDF notes", type=["pdf"], help="Text-based PDFs work best. Scanned PDFs may need OCR.")
    st.divider()
    st.caption("Privacy note")
    st.caption("Your PDF text is sent to the configured AI provider only when you ask a question. Do not upload confidential material.")
    st.caption("API keys stay in your local .env file and should never be committed to GitHub.")

if "chunks" not in st.session_state:
    st.session_state.chunks = []
if "doc_name" not in st.session_state:
    st.session_state.doc_name = ""
if "history" not in st.session_state:
    st.session_state.history = []

if uploaded:
    try:
        pages = extract_pdf(uploaded)
        st.session_state.chunks = split_pages(pages)
        st.session_state.doc_name = uploaded.name
        st.success(f"Loaded {uploaded.name}: {len(pages)} text pages and {len(st.session_state.chunks)} searchable passages.")
        if not pages:
            st.warning("No selectable text was found. This may be a scanned PDF; try a text-based PDF.")
    except Exception as exc:
        st.error(f"Could not read this PDF: {exc}")

if not st.session_state.chunks:
    c1, c2, c3 = st.columns(3)
    with c1:
        st.subheader("📄 Upload notes")
        st.write("Start with a lecture PDF or your own study notes.")
    with c2:
        st.subheader("🔎 Ask with evidence")
        st.write("Find relevant passages and see which page they came from.")
    with c3:
        st.subheader("🧠 Check understanding")
        st.write("Generate a short practice quiz from the material.")
    st.info("Upload a PDF from the left sidebar to begin.")
    st.stop()

st.markdown(f"**Current document:** {st.session_state.doc_name}")
tab_ask, tab_quiz, tab_about = st.tabs(["💬 Ask my notes", "🧠 Knowledge check", "ℹ️ How it works"])

with tab_ask:
    st.subheader("Ask a question")
    question = st.text_area("What would you like to understand?", placeholder="Example: Explain the main steps of the algorithm in simple words.", height=90)
    if st.button("Find answer", type="primary", disabled=not question.strip()):
        evidence = retrieve(question, st.session_state.chunks)
        if not evidence:
            st.warning("I couldn't find a relevant passage in this document. Try using words that appear in your notes.")
        else:
            client = get_client()
            if client is None:
                st.error("AI is not configured yet. Add GEMINI_API_KEY to your local .env file. See README for setup.")
            else:
                context = "\n\n".join([f"[Source: {st.session_state.doc_name}, Page {x['page']}]\n{x['text']}" for x in evidence])
                prompt = f"""You are LearnLens, a careful study tutor. Answer ONLY from the supplied excerpts.
If the excerpts do not support the answer, say: "I couldn't verify this from the uploaded material."
Explain clearly for a college beginner. Do not invent facts, formulas, or citations.
Cite every important claim using exactly [Page N]. Finish with a short 'Check the source' section.
QUESTION: {question}
UPLOADED MATERIAL EXCERPTS:
{context}"""
                try:
                    response = client.models.generate_content(
                        model="gemini-2.5-flash",
                        contents=prompt,
                        config=types.GenerateContentConfig(temperature=0.2)
                    )
                    st.markdown("### Answer")
                    st.markdown(response.text or "No answer was returned.")
                    st.markdown("### Retrieved evidence")
                    for item in evidence:
                        st.markdown(f'<div class="source"><b>Page {item["page"]}</b><br>{item["text"][:850]}{"…" if len(item["text"])>850 else ""}</div>', unsafe_allow_html=True)
                except Exception as exc:
                    st.error(f"The AI request failed: {exc}")
                    st.caption("Check your API key, internet connection and provider quota.")

with tab_quiz:
    st.subheader("Quick knowledge check")
    if st.button("Generate 5 practice questions", type="primary"):
        client = get_client()
        evidence = st.session_state.chunks[:12]
        if client is None:
            st.error("AI is not configured. Add GEMINI_API_KEY to your local .env file.")
        elif not evidence:
            st.warning("There is not enough extracted text to create a quiz.")
        else:
            material = "\n".join([f"[Page {x['page']}] {x['text']}" for x in evidence])
            prompt = f"""Create exactly 5 beginner-friendly multiple-choice questions based only on this material.
Return numbered questions, four options A-D, correct answer, and a one-sentence explanation with page citation.
Do not ask anything unsupported by the text.
MATERIAL:
{material}"""
            try:
                result = client.models.generate_content(model="gemini-2.5-flash", contents=prompt)
                st.markdown(result.text or "No questions were returned.")
            except Exception as exc:
                st.error(f"Quiz generation failed: {exc}")

with tab_about:
    st.subheader("How LearnLens works")
    st.markdown("""
1. **Extract:** The app reads selectable text from each PDF page.
2. **Retrieve:** It searches for passages containing terms related to your question.
3. **Explain:** The AI receives only those retrieved passages and is instructed not to guess.
4. **Verify:** You can inspect the retrieved page excerpts yourself.

**Current prototype limitations**
- PDF text extraction only; scanned-image OCR is not included.
- Retrieval uses lightweight keyword matching, not a trained vector database.
- Page references identify the PDF page extracted by the parser.
- AI answers can still be wrong; verify important information against your original notes.
- Uploaded content is processed in the current app session and sent to Google Gemini when you request AI generation.
""")

st.divider()
st.caption("LearnLens AI • Student learning companion • Prototype build")
