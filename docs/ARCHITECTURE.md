# LearnLens AI — Architecture

```mermaid
flowchart TD
    A[Student] --> B[Streamlit interface]
    B --> C[PDF uploader]
    C --> D[pypdf page text extraction]
    D --> E[Page-aware text chunks]
    E --> F[Keyword retrieval]
    F --> G[Relevant evidence excerpts]
    G --> H[Gemini API]
    H --> I[Grounded explanation]
    I --> J[Answer + retrieved page excerpts]
    E --> K[Quiz generation request]
    K --> H
```

## Request flow
1. The student uploads a PDF through the Streamlit sidebar.
2. The app extracts selectable text page by page and retains page numbers.
3. Text is split into overlapping passages.
4. The student's question is matched against passages using a simple keyword-frequency score.
5. The top passages are sent to Gemini with instructions to answer only from those excerpts.
6. The app displays the generated answer and the retrieved evidence passages.

## Trust boundaries
- The browser communicates with the Streamlit server.
- The API key is read from the server-side environment; it is not embedded in frontend code.
- Retrieved PDF excerpts are sent to Google Gemini when the student requests an AI answer or quiz.
- Uploaded content should not contain confidential or restricted information.

## Current limitations
Keyword retrieval is a baseline, not semantic search. A passage can be relevant without sharing exact words with the question. The app therefore exposes retrieved excerpts and tells users to verify the source. OCR, semantic embeddings, automated citation validation and formal evaluation are future work.
