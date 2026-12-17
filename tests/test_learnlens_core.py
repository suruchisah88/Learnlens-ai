import unittest

from learnlens_core import document_stats, retrieve, select_quiz_context, split_pages


class LearnLensCoreTests(unittest.TestCase):
    def test_split_preserves_page_and_overlap(self):
        chunks = split_pages([{"page": 3, "text": "abcdefghij"}], size=6, overlap=2)
        self.assertEqual([c["page"] for c in chunks], [3, 3])
        self.assertEqual(chunks[0]["text"], "abcdef")
        self.assertEqual(chunks[1]["text"], "efghij")

    def test_split_rejects_invalid_overlap(self):
        with self.assertRaises(ValueError):
            split_pages([], size=5, overlap=5)

    def test_retrieve_finds_relevant_passage(self):
        chunks = [
            {"page": 1, "text": "Photosynthesis converts light energy into chemical energy."},
            {"page": 2, "text": "A binary search repeatedly halves a sorted search interval."},
        ]
        result = retrieve("Explain binary search", chunks)
        self.assertEqual(result[0]["page"], 2)

    def test_retrieve_ignores_generic_stopwords(self):
        chunks = [{"page": 1, "text": "The material discusses recursion and base cases."}]
        self.assertEqual(retrieve("what is it", chunks), [])

    def test_quiz_context_spans_document(self):
        chunks = [{"page": i, "text": str(i)} for i in range(1, 31)]
        selected = select_quiz_context(chunks, max_chunks=5)
        self.assertEqual([c["page"] for c in selected], [1, 8, 15, 23, 30])

    def test_quiz_context_handles_zero_limit(self):
        self.assertEqual(select_quiz_context([{"page": 1, "text": "x"}], 0), [])

    def test_document_stats_are_count_based(self):
        pages = [
            {"page": 1, "text": "AI helps students learn."},
            {"page": 2, "text": "   "},
            {"page": 3, "text": "Python is useful."},
        ]
        chunks = [{"page": 1, "text": "AI helps"}, {"page": 3, "text": "Python"}]
        self.assertEqual(
            document_stats(pages, chunks),
            {"text_pages": 2, "passages": 2, "words": 7},
        )


if __name__ == "__main__":
    unittest.main()
