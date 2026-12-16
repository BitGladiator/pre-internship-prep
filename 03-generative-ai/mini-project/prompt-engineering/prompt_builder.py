def build_prompt(topic: str, task: str) -> str:

    prompt = f"""
You are a beginner-friendly programming tutor.

Context:
The learner is new to programming.

Topic:
{topic}

Task:
{task}

Instructions:
1. Use simple language.
2. Explain concepts step by step.
3. Include a Python code example.
4. Show the expected output.
5. Include two interview questions.

Format your response with clear headings.
"""

    return prompt
