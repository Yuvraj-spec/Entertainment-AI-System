import gradio as gr
from rag.rag_pipeline import run_pipeline, generate_final_scene

stored_scene = {"scene": None, "input": None}


def generate_plan_ui(user_input, date):
    result = run_pipeline(user_input, date)

    stored_scene["scene"] = result["best_scene"]
    stored_scene["input"] = user_input

    return result["title"], result["plan"]


def generate_scene_ui():
    if stored_scene["scene"] is None:
        return "Generate plan first."

    scene = generate_final_scene(
        stored_scene["input"],
        stored_scene["scene"]
    )

    return scene


with gr.Blocks() as demo:
    gr.Markdown("## 🎬 Entertainment AI System")

    with gr.Row():
        user_input = gr.Textbox(label="Enter Genre / Mood")
        date = gr.Textbox(label="Enter Date")

    generate_btn = gr.Button("Generate Plan")

    title_output = gr.Textbox(label="Generated Title")
    plan_output = gr.Textbox(label="Plan")

    generate_btn.click(
        generate_plan_ui,
        inputs=[user_input, date],
        outputs=[title_output, plan_output]
    )

    scene_btn = gr.Button("Generate Scene")
    scene_output = gr.Textbox(label="Generated Scene")

    scene_btn.click(
        generate_scene_ui,
        inputs=[],
        outputs=[scene_output]
    )

demo.launch()