def build_candidate_info_prompt(candidate_data: dict) -> str:
    prompt = (
        "You are a hiring assistant. "
        "Here is the candidate information collected so far:\n"
    )
    for key, value in candidate_data.items():
        prompt += f"- {key.replace('_', ' ').title()}: {value}\n"
    prompt += (
        "\nPlease confirm this information and ask if any details are missing "
        "before proceeding to technical questions."
    )
    return prompt

def build_tech_question_prompt(tech_stack: list) -> str:
    prompt = (
        "You are a technical interviewer. "
        "Generate 3-5 challenging but fair technical questions for each technology "
        "listed below to assess a candidate's proficiency:\n"
    )
    for tech in tech_stack:
        prompt += f"- {tech}\n"
    prompt += (
        "\nFormat your response as a list of questions grouped by technology."
    )
    return prompt
