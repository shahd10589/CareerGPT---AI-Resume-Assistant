import json

from backend.llm import CareerLLM


class ATSAnalyzer:

    def __init__(self):
        self.llm = CareerLLM().get_llm()

    def analyze(self, resume_text):

        prompt = f"""
You are an expert ATS Resume Reviewer.

Analyze the following resume.

Return ONLY valid JSON in this format:

{{
    "score": 90,
    "strengths": [
        "...",
        "..."
    ],
    "weaknesses": [
        "...",
        "..."
    ],
    "suggestions": [
        "...",
        "..."
    ]
}}

Resume:

{resume_text}
"""

        try:
            response = self.llm.invoke(prompt)

        except Exception as e:

            if "RESOURCE_EXHAUSTED" in str(e):

                return {
                    "score": "-",
                    "strengths": [],
                    "weaknesses": [],
                    "suggestions": [
                        "Gemini API quota exceeded. Please try again later or use another API key."
                    ]
                }

            raise

        content = response.content

        # Handle both string and list responses
        if isinstance(content, list):

            text = ""

            for item in content:

                if hasattr(item, "text"):
                    text += item.text

                elif isinstance(item, dict):
                    text += item.get("text", "")

                else:
                    text += str(item)

        else:
            text = str(content)

        text = text.strip()

        if text.startswith("```json"):
            text = text.replace("```json", "").replace("```", "").strip()

        try:
            return json.loads(text)

        except Exception:

            return {
                "score": 0,
                "strengths": [],
                "weaknesses": [],
                "suggestions": [
                    "Gemini returned an unexpected format.",
                    text
                ]
            }