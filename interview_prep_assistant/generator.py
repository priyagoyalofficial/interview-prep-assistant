from __future__ import annotations

from typing import Dict, List


def generate_interview_prep(job_description: str) -> Dict[str, List[str]]:
    """Generate likely interview questions, tips, and sample answers from a job description."""
    description = job_description.lower()
    technical_questions: List[str] = []
    behavioral_questions: List[str] = []

    if "python" in description:
        technical_questions.append("How have you used Python to build reliable backend systems?")
        technical_questions.append("How do you structure Python code for readability, testing, and maintainability?")
    if "api" in description or "apis" in description:
        technical_questions.append("How do you design and test APIs for scalability and maintainability?")
        technical_questions.append("How do you handle versioning, backwards compatibility, and API documentation?")
    if "data" in description and "pipeline" in description:
        technical_questions.append("Can you describe a data pipeline you built and the tradeoffs you considered?")
        technical_questions.append("How do you monitor and debug failures in a data pipeline?")
    if "product" in description or "manager" in description:
        technical_questions.append("How do you balance user needs, business goals, and technical constraints in product decisions?")
    if "growth" in description or "experiments" in description:
        technical_questions.append("How do you design experiments to drive measurable growth?")

    if not technical_questions:
        technical_questions.extend(
            [
                "How do you break down a complex technical problem into a practical implementation plan?",
                "What tradeoffs do you consider when choosing a technical approach?",
                "How have you improved performance or reliability in a system you maintained?",
                "How do you ensure the quality of your work through testing and review?",
                "How do you communicate technical decisions to non-technical stakeholders?",
            ]
        )

    behavioral_questions.extend(
        [
            "Tell me about a time you had to learn a new skill quickly to deliver results.",
            "Describe a situation where you had to work through ambiguity or incomplete information.",
            "Give an example of a time you received difficult feedback and how you responded.",
            "Tell me about a time you had to influence a team without direct authority.",
            "Describe a project where you had to balance speed and quality under pressure.",
            "Share an example of a time you made a mistake and what you learned from it.",
        ]
    )

    questions = technical_questions[:5] + behavioral_questions[:5]
    if len(questions) < 10:
        questions = (technical_questions + behavioral_questions)[:10]

    tips = [
        "Anchor your answer in a specific example and quantify impact where possible.",
        "Show how you learned from feedback, setbacks, or iteration.",
        "Connect your experience to the company’s stated priorities.",
    ]

    sample_answers = [
        "I usually start by understanding the problem, identifying the real user or business need, and defining a small measurable outcome before I build. That helps me stay focused, avoid overengineering, and show progress quickly.",
        "When I answer interview questions, I try to structure my response around the situation, the action I took, and the result I achieved. I also mention what I learned so the answer feels honest and reflective rather than rehearsed.",
        "I prefer to make decisions based on evidence, tradeoffs, and impact. If I am solving a technical problem, I clarify requirements, consider risks, and choose the simplest approach that can deliver value reliably.",
    ]

    return {
        "questions": questions,
        "technical_questions": technical_questions[:5],
        "behavioral_questions": behavioral_questions[:5],
        "tips": tips,
        "sample_answers": sample_answers,
    }
