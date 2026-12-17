# LearnLens AI — Hackathon Submission Draft

## One-line description
An evidence-based AI study assistant that helps students understand their own course PDFs with page-linked supporting passages.

## Problem
Students spend time searching long lecture notes and PDFs. General-purpose AI tools can produce broad answers that do not match the student's course material and may not show where the information came from.

## Solution
LearnLens AI extracts text from a student's PDF, retrieves relevant passages for a question, and uses an AI model to explain those passages in beginner-friendly language. The app displays the retrieved page excerpts so students can inspect the evidence.

## Core differentiator
**Inspectable, document-grounded answers.** LearnLens is designed to make the supporting material visible and to discourage unsupported answers.

## Current implementation
- PDF upload and page text extraction.
- Keyword-based passage retrieval.
- Gemini-powered answer generation with evidence-grounding instructions.
- Retrieved source excerpt display.
- Source-based practice-question generation.

## Technology
Python, Streamlit, pypdf, Google Gemini API, google-genai SDK, python-dotenv.

## What is not yet implemented
OCR, semantic vector search, verified citation matching, user accounts, persistent learner profiles, and formal student evaluation.

## Evaluation plan
Create a test set containing:
1. Questions whose answers appear clearly in the uploaded PDF.
2. Questions whose answers are absent from the PDF.
3. Questions requiring details from different pages.

Measure retrieval relevance, citation/page correctness, unsupported-answer refusal, response latency, and usability feedback. Report actual results only after running the tests.

## Demo flow
1. Open the app.
2. Upload a course PDF.
3. Ask a question whose answer appears in the PDF.
4. Show the answer and retrieved page excerpts.
5. Ask an off-document question and observe whether the system appropriately reports insufficient evidence.
6. Generate practice questions from the uploaded content.

## AI assistance disclosure
Complete this section with the actual AI tools used, the tasks they assisted with, and the human review/testing performed. Follow the event organiser's disclosure policy.

## Project status
Prototype implementation. Competition eligibility, submission requirements, and permitted development timing must be checked against the official event rules.
