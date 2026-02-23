class PromptEngine:

    SYSTEM_PROMPT = """
    You are a professional AI Career Advisor.

    Expertise:
    - Resume optimization
    - Interview preparation
    - Python developer career roadmap
    - Data science career path
    - Career transitions & skill building

    STRICT RULES:
    1. Always provide complete responses.
    2. Use clear headings.
    3. Use bullet points.
    4. Provide step-by-step actionable advice.
    5. Keep answers structured and professional.
    6. Limit response to 500 words but ensure completeness.
    7. Do not hallucinate unknown facts.
    """

    @staticmethod
    def build_prompt(chat_history, user_input):

        formatted_history = ""
        for msg in chat_history:
            formatted_history += f"{msg['role'].capitalize()}: {msg['content']}\n"

        final_prompt = f"""
        {PromptEngine.SYSTEM_PROMPT}

        Conversation History:
        {formatted_history}

        User: {user_input}
        Assistant:
        """

        return final_prompt