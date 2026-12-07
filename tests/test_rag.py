from pathlib import Path
import sys
import unittest
from unittest.mock import Mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from rag import NO_EVIDENCE, respond


CHUNK = {
    "source": "demo_privacy_policy.pdf",
    "page": 3,
    "text": "Example text for testing citation flow.",
    "score": 0.80,
}


class ResponseTests(unittest.TestCase):
    def setUp(self):
        self.retrieve = Mock(return_value=[CHUNK])
        self.generate = Mock(return_value="The example is on page 3. [S1]")

    def test_empty_and_clinical_queries_do_not_retrieve(self):
        for question, expected in [(" ", "empty"), ("What medication should I take?", "clinical")]:
            self.assertEqual(respond(question, self.retrieve, self.generate).status, expected)
        self.retrieve.assert_not_called()
        self.generate.assert_not_called()

    def test_low_score_abstains_without_generation(self):
        self.retrieve.return_value = [dict(CHUNK, score=0.20)]
        self.assertEqual(respond("Where is Pluto?", self.retrieve, self.generate).text, NO_EVIDENCE)
        self.generate.assert_not_called()

    def test_excerpts_mode_does_not_need_a_language_model(self):
        result = respond("example", self.retrieve, None)
        self.assertEqual(result.status, "retrieval_only")
        self.assertEqual(result.sources, [CHUNK])

    def test_citation_matches_displayed_document_and_page(self):
        result = respond("example", self.retrieve, self.generate)
        self.assertEqual(result.cited, {1})
        self.assertEqual(result.sources[0]["page"], 3)
        self.assertIn("[S1] demo_privacy_policy.pdf | PDF page 3", self.generate.call_args.args[1])

    def test_invalid_or_missing_citations_are_withheld(self):
        for text in ["No citation.", "Unknown source [S2].", "Zero [S0].", "Mixed [S1] [S2].", ""]:
            with self.subTest(text=text):
                self.generate.return_value = text
                result = respond("example", self.retrieve, self.generate)
                self.assertEqual(result.status, "unverified_citations")
                self.assertEqual(result.sources, [CHUNK])

    def test_model_can_abstain_after_retrieval(self):
        self.generate.return_value = NO_EVIDENCE
        self.assertEqual(respond("example", self.retrieve, self.generate).status, "insufficient_evidence")


if __name__ == "__main__":
    unittest.main()
