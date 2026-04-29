from rag.retrieval import retrieve
from agent.title_generator import generate_title
from agent.planner import create_plan


def run_agent(genre, date):

    scenes = retrieve(genre, k=3)

    best_scene = scenes[0]   # top-ranked
    title = generate_title(best_scene)
    plan = create_plan(title, date)

    return {
        "title": title,
        "plan": plan,
        "context": best_scene
    }