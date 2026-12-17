# LearnLens AI — 90-second pitch

## Opening
Students often have to search through long lecture PDFs to find one clear explanation. A general AI chatbot can answer quickly, but the answer may not match the teacher's material and students may not know which source to trust.

## Solution
LearnLens AI turns a student's own course PDF into a study workspace. The student uploads notes, asks a question, and the app retrieves relevant passages before asking an AI model to explain them. The retrieved PDF page excerpts remain visible so the student can verify the answer.

## What makes it different
The key idea is evidence visibility. LearnLens does not just display an answer: it shows the passages used to produce it. If retrieval finds no matching passage, the prototype asks the student to try a more specific question rather than pretending it found evidence.

## Current prototype
- Upload and extract text from a PDF.
- Split text into overlapping passages while retaining PDF page numbers.
- Retrieve passages using lightweight keyword matching.
- Ask Gemini to explain only the retrieved excerpts.
- Display the source excerpts and generate practice questions.

## Architecture
Streamlit interface → pypdf extraction → passage splitting and keyword retrieval → Google Gemini API → answer and evidence display.

## Honest status
The source code and automated core tests are in the GitHub repository. The latest GitHub Actions run passed the Python syntax check and five unit tests. The hosted app, real Gemini integration, and end-to-end PDF flows still require manual deployment and testing. This is a prototype, not a validated production product.

## Next validation
Test with a small set of course PDFs and questions. Measure whether retrieval finds the correct page, whether answers are supported by those pages, whether unsupported questions are handled honestly, and whether students find the evidence useful.

## Closing
LearnLens aims to make AI-assisted studying more transparent: not only "here is an answer," but "here is the part of your material that supports it."
