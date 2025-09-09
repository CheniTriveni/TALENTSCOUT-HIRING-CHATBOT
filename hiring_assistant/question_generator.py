import re

def generate_questions(llm_response: str) -> dict:
    """
    Parses LLM response text to extract questions grouped by technology.
    Returns:
        dict: { "Python": [q1, q2, ...], "Django": [q1, q2, ...], ... }
    """
    questions = {}
    current_tech = None

    lines = llm_response.splitlines()
    for line in lines:
        # Match tech headers like: Python:
        tech_header_match = re.match(r"^\s*[-*]?\s*(\w+):\s*$", line)
        if tech_header_match:
            current_tech = tech_header_match.group(1)
            questions[current_tech] = []
            continue

        # Match numbered questions
        question_match = re.match(r"^\s*\d+\. (.+)", line)
        if question_match and current_tech:
            questions[current_tech].append(question_match.group(1).strip())

    return questions
