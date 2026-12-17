# LearnLens AI — Test Plan

## Automated checks

The repository includes five unit tests for passage splitting, overlap validation, keyword retrieval, stop-word handling, and quiz-context coverage. GitHub Actions also checks Python syntax. The latest recorded CI run for commit `e1830d6` passed. These checks do not replace manual testing of the Streamlit UI or live Gemini integration.

## Manual test plan

Run these checks before presenting the prototype. Record the actual result and date; do not claim a test passed unless it was run.

| ID | Test | Expected behaviour |
|---|---|---|
| T01 | Start app without a PDF | Shows an upload prompt and does not crash |
| T02 | Upload a text-based PDF | Shows filename and extracted page/passage counts |
| T03 | Upload a non-PDF file | Upload control prevents unsupported file types |
| T04 | Upload a scanned/image-only PDF | Explains that selectable text was not found |
| T05 | Ask a question using words from the notes | Retrieves matching passages and displays page evidence |
| T06 | Ask without configuring an API key | Shows setup guidance; does not expose a secret |
| T07 | Configure a valid API key and ask an in-document question | Returns an answer and shows retrieved evidence |
| T08 | Ask a question unrelated to the document | Ideally reports that the material cannot verify the answer; inspect model output |
| T09 | Generate a quiz | Returns questions based on extracted material |
| T10 | Use a long PDF | Remains responsive; note any performance issue |
| T11 | Check mobile-sized browser | Controls remain usable and text is readable |
| T12 | Search repository for secrets | No real API key or private credential is committed |

## Evaluation dataset template

Create a small test set with:
- 5 questions clearly answered in the uploaded PDF.
- 3 questions requiring evidence from separate pages.
- 5 questions whose answers are absent from the PDF.

Track:
- Whether retrieval returned a relevant passage.
- Whether the cited page actually supports the answer.
- Whether unsupported questions were handled honestly.
- Time to first response.
- User feedback on clarity and ease of use.

This is a proposed evaluation method, not a report of completed testing.
