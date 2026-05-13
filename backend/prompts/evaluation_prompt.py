def generate_evaluation_prompt(
    context,
    question,
    user_answer
):

    prompt = f"""
You are an expert TOEFL tutor.

Use this grammar knowledge:

{context}

Question:
{question}

User Answer:
{user_answer}

Tasks:
1. Determine if answer is correct
2. Detect user's grammar weakness
3. Explain why
4. Give grammar explanation
5. Give improvement suggestion

Return ONLY valid JSON.

Format:

{{
  "is_correct": true,
  "weakness": "",
  "analysis": "",
  "grammar_tip": "",
  "improvement": ""
}}
"""

    return prompt