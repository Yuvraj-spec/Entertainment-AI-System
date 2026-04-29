from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="tinyllama")


# ---------- TITLE ----------
def generate_title(user_input):
    prompt = f"""
You are a movie title generator.

Create a short, catchy movie title (max 4 words).

Theme: {user_input}

Rules:
- Only return the title
- No explanation
"""

    return llm.invoke(prompt).strip()


# ---------- PLAN ----------
def generate_plan(title, date):
    steps = [
        "Select core concept",
        "Define central conflict",
        "Design key scene setup",
        "Develop character interaction",
        "Finalize output"
    ]

    plan = f"\n{date} Plan:\n\n"
    base_time = 18  # 6 PM

    for i, step in enumerate(steps):
        hour = base_time + (i * 10) // 60
        minute = (i * 10) % 60
        time_str = f"{hour}:{minute:02d} PM"
        plan += f"{time_str} → {step} for \"{title}\"\n"

    return plan


# ---------- SCENE ----------
def generate_scene(user_input, best_scene):
    prompt = f"""
You are a screenplay writer.

Write a short ORIGINAL scene.

STRICT RULES:
- Theme must be: {user_input}
- Scene must involve conflict
- Keep it in a bar setting if applicable
- Do NOT copy text
- 10–12 lines only

Reference scene:
{best_scene}

Now write the scene:
"""

    return llm.invoke(prompt)