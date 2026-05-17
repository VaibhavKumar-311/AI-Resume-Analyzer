import logging
from groq import Groq
from flask import current_app
from app.resume.prompts import INTERVIEW_PROMPT

logger = logging.getLogger(__name__)

def generate_questions(resume_text, missing_skills):
    """
    Generates interview questions based on candidate's resume and missing skills using Groq LLM.
    """
    if not resume_text or not resume_text.strip():
        return "AI Error: Resume content is empty or unreadable."

    try:
        api_key = current_app.config.get("GROQ_API_KEY")
        if not api_key:
            logger.error("Groq API key missing in application config.")
            return "AI Error: Server configuration issue (missing API Key)."

        client = Groq(api_key=api_key)

        # Dynamic template injection using centralized prompt
        formatted_prompt = INTERVIEW_PROMPT.format(
            resume_text=resume_text.strip(),
            missing_skills=missing_skills.strip() if missing_skills else "None specified"
        )

        logger.info("Sending interview generation request to Groq LLM.")
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": formatted_prompt
                }
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.3
        )

        if not chat_completion.choices or not chat_completion.choices[0].message.content:
            logger.warning("Empty response received from Groq model.")
            return "AI Error: Received empty response from AI model."

        return chat_completion.choices[0].message.content

    except Exception as e:
        logger.error(f"Error during AI Interview Generation: {str(e)}", exc_info=True)
        return f"AI Error: Unable to generate questions due to system error. ({str(e)})"