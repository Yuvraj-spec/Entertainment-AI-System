def plan_task(user_input):
    return {
        "query": user_input.strip(),
        "strategy": "rag",
        "max_attempts": 2
    }