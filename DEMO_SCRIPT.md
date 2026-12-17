# LearnLens AI — Demo checklist and script

## Before the event
- Deploy the Streamlit app from the GitHub repository.
- Add GEMINI_API_KEY privately in Streamlit app Secrets.
- Open the deployed URL and test with a non-confidential, text-based course PDF.
- Prepare one question whose answer is clearly stated in the PDF.
- Prepare one unrelated question to demonstrate the retrieval fallback.
- Test quiz generation and confirm that page references correspond to the uploaded PDF.
- Have a short screen recording or screenshots ready as a backup, but label them as a recording if live service is unavailable.

## 2-minute demo
1. **Introduce the problem (15 sec):** "Students lose time searching long course notes, and generic AI answers may not show whether they match the course material."
2. **Upload (20 sec):** Upload a text-based PDF and show the extracted page and passage count.
3. **Ask (35 sec):** Ask a question that the PDF answers. Show the explanation and retrieved source passages.
4. **Verify (20 sec):** Point to the page number and show how a student can inspect the source rather than accepting an unsupported answer.
5. **Knowledge check (20 sec):** Generate a short quiz from the document.
6. **Limitations (10 sec):** State that this prototype currently supports selectable-text PDFs and keyword retrieval; scanned PDF OCR and semantic retrieval are future work.

## Questions judges may ask
**How is this different from a general chatbot?**  
It uses the learner's uploaded material as the retrieval source and exposes the retrieved passages for verification.

**Does it guarantee correct answers?**  
No. It reduces unsupported responses by constraining the prompt and displaying evidence, but AI output can still be wrong and must be checked.

**What happens if the answer is not in the PDF?**  
If retrieval finds no matching passage, the app tells the learner that it could not find relevant material. If weakly related passages are retrieved, the model is instructed to say when they do not support an answer.

**What are the limitations?**  
The current prototype uses text extraction and keyword matching. It does not include OCR or semantic vector search.

**What did AI help with?**  
AI assistance was used during development. Disclose the actual tools and extent of assistance according to each hackathon's rules. Do not claim unaided authorship.
