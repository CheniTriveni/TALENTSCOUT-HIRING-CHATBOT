from prompt_engineering import build_candidate_info_prompt, build_tech_question_prompt
from services.llm_client import LLMClient

class ConversationManager:
    def __init__(self):
        self.llm = LLMClient()
        self.context = []
    # ...


    def handle_fallback(self):
        return "Sorry, I didn't quite get that. Could you please rephrase or provide more details?"

    def end_conversation(self):
        return "Thank you for your time! Our recruitment team will get back to you shortly. Have a great day!"
