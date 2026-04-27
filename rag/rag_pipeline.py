from rag.retrieval import hybrid_search
from rag.generator import generate_scene_output


def generate_scene(query: str):

    print("Step 1: Retrieval started...")
    scenes = hybrid_search(query, k=3)
    print("Step 1: Retrieval done")

    if not scenes:
        return "No relevant scenes found."

    print("Step 2: Generation started...")
    result = generate_scene_output(query, scenes)
    print("Step 2: Generation done")

    return result


if __name__ == "__main__":
    print("Program started")

    query = "Two strangers meet in a bar and a misunderstanding leads to a fight."
    
    output = generate_scene(query)

    print("\n=== GENERATED SCENE ===\n")
    print(output)