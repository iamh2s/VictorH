# core/ai.py

from groq import Groq
import config.settings as settings

client = Groq(api_key=settings.GROQ_API_KEY)

def ask_groq(prompt):

    settings.conversation_history.append({"role": "user", "content": prompt})

    if len(settings.conversation_history) > 10:
        settings.conversation_history = settings.conversation_history[-10:]

    models = [
        "llama-3.3-70b-versatile",
        "llama-3.3-70b-specdec",
        "llama-3.1-8b-instant"
    ]

    system_message = {
        "role": "system",
        "content": "You are Victor 3.7, a friendly, intelligent AI voice assistant."
    }

    for model in models:
        try:
            completion = client.chat.completions.create(
                model=model,
                messages=[system_message] + settings.conversation_history,
                temperature=0.7,
                max_tokens=150
            )
            response = completion.choices[0].message.content.strip()
            settings.conversation_history.append(
                {"role": "assistant", "content": response}
            )
            return response

        except Exception as e:
            print(f"Model {model} failed:", e)
            continue

    return "I'm having trouble connecting right now. Try again."
