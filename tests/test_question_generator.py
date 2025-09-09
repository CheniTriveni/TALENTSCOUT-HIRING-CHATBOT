import unittest
from hiring_assistant import question_generator as qg

class TestQuestionGenerator(unittest.TestCase):

    def test_generate_questions(self):
        llm_response = """
        Python:
        1. What is a lambda function?
        2. Explain decorators.

        Django:
        1. What is middleware?
        2. How does ORM work?
        """
        questions = qg.generate_questions(llm_response)
        self.assertIn("Python", questions)
        self.assertIn("Django", questions)
        self.assertEqual(len(questions["Python"]), 2)
        self.assertEqual(questions["Python"][0], "What is a lambda function?")
        self.assertEqual(questions["Django"][1], "How does ORM work?")

if __name__ == "__main__":
    unittest.main()
