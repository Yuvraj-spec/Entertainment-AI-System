from rag.retrieval import hybrid_search
from langchain_ollama import OllamaLLM

llm = OllamaLLM(
    model="tinyllama",
    temperature=0.7
)

def generate_scene_output(user_prompt, retrieved_scenes):

    # Use top 3 scenes
    context = "\n\n".join([scene[:300] for scene in retrieved_scenes[:1]])

    prompt = f"""
You are a professional screenplay writer.

Your task:
Write ONE short screenplay scene.

STRICT RULES:
- ONLY output the scene (no explanations)
- DO NOT repeat the instructions
- DO NOT include the word "Context"
- DO NOT generate multiple scenes
- Max 12 lines total
- Stop after one scene

FORMAT:
INT. LOCATION - TIME
Action line
CHARACTER: Dialogue

Reference scenes:
{context}

User request:
{user_prompt}

Output ONLY the final scene:
"""

    response = llm.invoke(prompt)

    # Trim to ~12 lines
    lines = response.strip().split("\n")
    clean_output = "\n".join(lines[:12])

    return clean_output