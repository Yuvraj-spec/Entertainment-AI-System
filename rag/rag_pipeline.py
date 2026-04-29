from rag.retrieval import hybrid_search
from rag.generator import generate_title, generate_plan, generate_scene


def run_pipeline(user_input, date):
    print("Step 1: Retrieval...")

    results = hybrid_search(user_input, k=5)

    if not results:
        return {
            "title": "No Result",
            "plan": "No plan available",
            "scene": "No scene generated"
        }

    # 🔥 CRITICAL FIX → choose best scene ONLY
    best_scene = results[0]

    print("Step 2: Title generation...")
    title = generate_title(user_input)

    print("Step 3: Planning...")
    plan = generate_plan(title, date)

    return {
        "title": title,
        "plan": plan,
        "best_scene": best_scene
    }


def generate_final_scene(user_input, best_scene):
    print("Step 4: Scene generation...")
    return generate_scene(user_input, best_scene)