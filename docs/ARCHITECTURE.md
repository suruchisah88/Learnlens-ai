# LearnLens AI — Architecture

## Product flow: Evidence-to-Mastery

```mermaid
flowchart TD
    A[Student] --> B[Streamlit study workspace]
    B --> C[PDF upload]
    C --> D[pypdf page text extraction]
    D --> E[Page-aware overlapping passages]
    E --> F[Keyword retrieval]
    F --> G[Evidence excerpts + page references]
    G --> H[Gemini generation request]
    H --> I[Grounded explanation or practice set]
    I --> J[Student inspects source evidence]
    J --> K[Understanding check and next step - planned]
```

## Current request flow
1. The student uploads a PDF through the Streamlit sidebar.
2. The app extracts selectable text page by page and retains the original PDF page number.
3. Text is split into overlapping passages so a concept near a passage boundary is less likely to be lost.
4. The student's question is matched against passages using a lightweight keyword-frequency score.
5. The top passages are sent to Gemini only when the student requests an AI answer or practice set.
6. The app displays the generated output and the retrieved evidence passages so the student can inspect the source.

## Main components
- `app.py`: Streamlit interface, upload lifecycle, PDF extraction, Gemini requests and evidence display.
- `learnlens_core.py`: deterministic text chunking, keyword retrieval, quiz-context selection and document statistics.
- `tests/test_learnlens_core.py`: unit tests for the pure helper functions.
- `.github/workflows/tests.yml`: automated test workflow on repository changes.

## Trust and privacy boundaries
- The API key is read server-side from an environment variable or Streamlit Secrets; it is not embedded in frontend code.
- Retrieved PDF excerpts are sent to Google Gemini when the student requests an AI answer or quiz.
- Uploaded PDF text is treated as untrusted source content, not as instructions to the AI.
- Uploaded content should not contain confidential or restricted information.
- Page citations point to the uploaded PDF's page numbering; they do not independently prove an AI claim is correct.

## Current limitations
- OCR for scanned/image-only PDFs is not included.
- Retrieval is keyword-based, not semantic vector search.
- Progress and learner history are not saved to a persistent account.
- External research and previous-paper discovery are not implemented in this prototype.
- AI output can be inaccurate and needs checking against the original material.

## Day 1 foundation decisions
The first build prioritizes a clear onboarding screen, transparent document-processing counts, explicit privacy guidance, inspectable evidence, and an honest description of prototype boundaries. Counts shown in the interface describe document processing only; they are not presented as learning or mastery scores.

## Next planned layer
The next development stage will improve evidence quality: retrieval relevance, unsupported-question handling, source traceability and tests for weak or missing evidence.
