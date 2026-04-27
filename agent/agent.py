from agent.planner import plan_task
from agent.tools import generate_scene_tool
from agent.evaluator import evaluate_output
from config.settings import MAX_RETRIES


def run_agent(user_input):

    plan = plan_task(user_input)

    for attempt in range(MAX_RETRIES):
        
        print(f"Agent attempt: {attempt+1}")
        
        result = generate_scene_tool(plan["query"])
        
        is_valid, processed = evaluate_output(result)
        
        if is_valid:
            return processed
        
        print("Retrying due to:", processed)

    return result