import json

from backend.llm import CareerLLM


class JobMatcher:

    def __init__(self):

        self.llm = CareerLLM().get_llm()

    def analyze(self, resume_text, job_description):

        prompt = f"""
You are an AI Career Coach.

Compare the Resume with the Job Description.

Return ONLY valid JSON.

Format:

{{
"match_score":85,

"matching_skills":[
"..."
],

"missing_skills":[
"..."
],

"recommendations":[
"..."
]
}}

Resume:

{resume_text}

----------------------

Job Description:

{job_description}
"""

        response = self.llm.invoke(prompt)

        content = response.content

        if isinstance(content, list):

            text = ""

            for item in content:

                if isinstance(item, dict):
                    text += item.get("text", "")
                else:
                    text += str(item)

        else:
            text = str(content)

        text = text.strip()

        if text.startswith("```json"):
            text = text.replace("```json", "")
            text = text.replace("```", "").strip()

        try:
            return json.loads(text)

        except Exception:

            return {
                "match_score": 0,
                "matching_skills": [],
                "missing_skills": [],
                "recommendations": [
                    "Unable to analyze job description."
                ]
            }