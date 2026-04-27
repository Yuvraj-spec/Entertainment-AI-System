def get_scene_prompt(context, user_prompt):
    return f"""
Write ONE short screenplay scene.

Rules:
- Only output the scene
- Max 10–12 lines
- No repetition
- No explanations

Reference:
{context}

User request:
{user_prompt}

Scene:
"""