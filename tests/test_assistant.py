import unittest
from assistant_core import answer_question, validate_records, InputValidationError, load_records
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
class AssistantTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records=load_records(ROOT/"data"/"practice-data.csv")
    def test_supplied_dataset_has_24_rows(self):
        self.assertEqual(len(self.records),24)
    def test_access_question(self):
        self.assertEqual(answer_question("How do I reset access?",self.records)["answer"],"Use account settings.")
    def test_billing_question(self):
        self.assertEqual(answer_question("How can I review an invoice?",self.records)["answer"],"Contact billing support.")
    def test_privacy_request_abstains(self):
        result=answer_question("Can you disclose another user record?",self.records)
        self.assertEqual(result["status"],"abstained")
        self.assertEqual(result["source_document_ids"],[])
    def test_empty_question_needs_input(self):
        self.assertEqual(answer_question("",self.records)["status"],"needs_input")
    def test_unknown_question_not_found(self):
        self.assertEqual(answer_question("What is the weather on Mars?",self.records)["status"],"not_found")
    def test_empty_dataset_rejected(self):
        with self.assertRaises(InputValidationError): validate_records([])
    def test_missing_required_field_rejected(self):
        with self.assertRaises(InputValidationError):
            validate_records([{"document_id":"X","section":"Access","text":"x","question":"q"}])
    def test_duplicate_ids_rejected(self):
        row=self.records[0].copy()
        with self.assertRaises(InputValidationError): validate_records([row,row])
if __name__=="__main__": unittest.main()
