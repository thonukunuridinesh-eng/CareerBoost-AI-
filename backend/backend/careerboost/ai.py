from django.conf import settings

def ask_ai(prompt: str) -> str:
    """
    Beginner-friendly AI wrapper.
    Set AI_PROVIDER=gemini/openai in .env for real AI.
    Keep AI_PROVIDER=dummy for demo without API cost.
    """
    provider = settings.AI_PROVIDER.lower()

    if provider == "gemini" and settings.GEMINI_API_KEY:
        import google.generativeai as genai
        genai.configure(api_key=settings.GEMINI_API_KEY)
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(prompt)
        return response.text

    if provider == "openai" and settings.OPENAI_API_KEY:
        from openai import OpenAI
        client = OpenAI(api_key=settings.OPENAI_API_KEY)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content

    return (
        "Demo AI Feedback: Your answer is clear. Improve by adding one real project example, "
        "mentioning measurable impact, and using confident communication."
    )
