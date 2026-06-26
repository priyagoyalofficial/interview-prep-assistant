import unittest

from interview_prep_assistant.generator import generate_interview_prep


class InterviewPrepGeneratorTests(unittest.TestCase):
    def test_generates_questions_from_job_description(self):
        job_description = "We are hiring a Python backend engineer to build APIs and lead data pipelines."

        result = generate_interview_prep(job_description)

        self.assertIn("questions", result)
        self.assertIn("technical_questions", result)
        self.assertIn("behavioral_questions", result)
        self.assertGreaterEqual(len(result["technical_questions"]), 5)
        self.assertGreaterEqual(len(result["behavioral_questions"]), 5)
        self.assertGreaterEqual(len(result["questions"]), 10)
        self.assertTrue(any("Python" in question for question in result["technical_questions"]))
        self.assertTrue(any("API" in question for question in result["technical_questions"]))

    def test_generates_tips_and_sample_answers(self):
        job_description = "Senior product manager for growth experiments and cross-functional teams."

        result = generate_interview_prep(job_description)

        self.assertIn("tips", result)
        self.assertIn("sample_answers", result)
        self.assertGreaterEqual(len(result["tips"]), 2)
        self.assertGreaterEqual(len(result["sample_answers"]), 2)


if __name__ == "__main__":
    unittest.main()
