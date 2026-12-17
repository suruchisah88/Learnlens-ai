# LearnLens AI — Product Strategy

## Product promise
LearnLens AI turns study material into a verifiable learning journey. It does not merely generate answers: it shows the evidence used, checks whether a learner understood the concept, and recommends a useful next step.

## Distinctive product experience: Evidence-to-Mastery Loop
1. **Ask:** The learner asks a question about their uploaded material.
2. **Trace:** The system retrieves relevant passages and displays their document page references.
3. **Explain honestly:** The answer must stay within the retrieved evidence and explicitly say when the material is insufficient.
4. **Check understanding:** The learner answers a short question about the concept.
5. **Diagnose:** The system identifies the concept to revisit from the learner's response, without pretending that one answer proves mastery.
6. **Improve:** The learner gets a focused next-step recommendation and can retry.

## Product principles
- Evidence before confidence: show source passages, not unsupported confidence scores.
- Honest uncertainty: distinguish document-supported answers from general research.
- Learning over engagement: recommendations should help the learner, not maximize time in the app.
- Privacy by design: explain what data is sent to AI providers; never commit API keys or private student documents.
- Accessible and usable: clear language, responsive layout, keyboard-friendly controls, and helpful error states.
- Measurable claims: do not claim improved grades or learning outcomes without user testing.

## Five-day development plan
### Day 1 — Product foundation and experience — COMPLETE
- Audited the current app, helper functions and automated tests.
- Defined the Evidence-to-Mastery Loop and documented the architecture.
- Improved the first-use landing experience and the loaded-document workspace.
- Added transparent counts for indexed text pages and searchable passages; these are explicitly not presented as learning scores.
- Clarified privacy, API-key handling, source inspection and prototype limitations.
- Added unit coverage for document statistics and a quiz-context edge case.
- GitHub Actions passed for the foundation app update and the final Day 1 documentation commit.

### Day 1 acceptance boundary
The foundation is complete for this development stage. The app still requires a live user-side PDF/API-key integration check; no live deployment or Gemini request is claimed as verified.

### Day 2 — Evidence quality
- Improve retrieval relevance and source traceability.
- Make unsupported questions fail safely.
- Add tests for weak/no evidence and page attribution.

### Day 3 — Understanding and progress
- Add a structured knowledge check.
- Record attempts and topic-level practice history in the session.
- Show cautious progress indicators based on actual attempts, not invented mastery.

### Day 4 — Research and exam workflow
- Add a clearly separated research workflow with source links where available.
- Add previous-paper/topic analysis only where users provide papers or reliable sources.
- Improve quiz usability and explain answers with source references.

### Day 5 — Reliability and presentation
- Run automated tests and manual integration checks.
- Test with multiple real, non-sensitive PDFs.
- Fix deployment issues, update documentation, and prepare a concise live demo.
- Report implemented, tested, and planned capabilities separately.

## Scope discipline
The broader product vision includes the eleven user-proposed areas. They will be represented in the product roadmap, but the hackathon build must prioritize a small number of deeply integrated, demonstrable workflows. A feature is not considered complete until its core path is implemented and tested.

## Current baseline
The existing prototype supports text-based PDF upload, keyword retrieval, Gemini-generated document-grounded answers, evidence excerpts with PDF page numbers, and AI-generated multiple-choice practice. OCR, semantic retrieval, persistent accounts/progress, external research integrations, and live deployment are not yet verified.
