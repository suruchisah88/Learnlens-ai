# LearnLens AI

**Evidence-based learning from your own study materials.**

LearnLens AI is a student-focused study assistant. Upload a text-based PDF, ask a question, and receive an explanation based on retrieved passages from that document, alongside page-level evidence you can inspect.

> Status: prototype. This repository contains an initial working implementation. It has not yet been independently evaluated with a student test group, and no competition result is claimed.

## Why it exists

Students often search through long lecture PDFs and notes to find explanations. General-purpose AI answers may not match the course material or show where a claim came from. LearnLens aims to make document-based study more inspectable.

## Current features

- PDF upload and page-aware text extraction.
- Lightweight keyword retrieval of relevant passages.
- AI explanations grounded in retrieved excerpts.
- Evidence panel showing the retrieved page text.
- Practice-question generation based on the uploaded material.
- Clear setup and API-key handling guidance.

## Technology

- Python
- Streamlit
- Google Gemini API via the official `google-genai` SDK
- pypdf for PDF text extraction
- python-dotenv for local environment configuration

## Run locally

Requires Python 3.10 or newer.

1. Clone the repository:

   ```bash
   git clone https://github.com/suruchisah88/Learnlens-ai.git
   cd Learnlens-ai
   ```

2. Create and activate a virtual environment:

   **Windows**
   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and add your own Gemini API key:

   ```text
   GEMINI_API_KEY=your_api_key_here
   ```

   Keep `.env` private. Never commit API keys.

5. Start the app:

   ```bash
   streamlit run app.py
   ```

## Automated tests

The retrieval and document-chunking helpers have unit tests. Run them from the repository root:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions also runs these tests on pushes and pull requests. A workflow file is not proof that the workflow has passed; check the Actions tab for the actual run result.

## Deploy on Streamlit Community Cloud

1. Push the repository to GitHub (already done for this project).
2. In Streamlit Community Cloud, create an app from this repository and select `app.py`.
3. In the app's **Settings → Secrets**, add:

   ```toml
   GEMINI_API_KEY = "your_real_key"
   ```

4. Save and wait for the deployment. Keep the key private; never put it in a source file or commit it to GitHub.

The app is not considered deployed until the hosted URL opens successfully and the upload, question, and quiz flows have been tested.

## How it works

1. PDF pages are read and split into overlapping text passages.
2. A simple keyword scorer retrieves passages related to the question.
3. The selected excerpts are sent to Gemini with instructions to answer only from the provided material.
4. The UI displays the answer and retrieved page excerpts so the learner can check the source.

## Limitations and responsible use

- Scanned PDFs and image-only documents are not supported by the current text extraction workflow.
- Retrieval is keyword-based and may miss semantically related passages.
- Page citations refer to extracted PDF page numbers; users should verify them against the original file.
- AI output may be inaccurate. Check important academic claims against the original notes and instructor guidance.
- When using Gemini, relevant excerpts from the uploaded document are sent to Google's service. Do not upload confidential or restricted documents.
- The app is an educational aid, not a replacement for teachers or official course material.

## Roadmap

- OCR for scanned documents.
- Stronger semantic retrieval with embeddings.
- Exact citation validation and automated evaluation set.
- Learner progress and topic mastery tracking.
- Accessibility and multilingual improvements.

## AI-assisted development disclosure

This project is being developed with AI assistance. The project owner should review, understand, test and disclose the actual use of AI tools in accordance with each event's rules. Do not claim unperformed testing or independent authorship of AI-generated code.

## License

MIT License. See [LICENSE](LICENSE).
