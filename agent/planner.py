def generate_plan(title, user_input, date):
    """
    Generates a dynamic execution plan based on user intent.
    """

    user_input_lower = user_input.lower()

    # ---------- Dynamic Task Selection ----------
    if "fight" in user_input_lower or "action" in user_input_lower:
        steps = [
            "Identify combat setting",
            "Define conflict trigger",
            "Design action choreography",
            "Develop character confrontation",
            "Finalize intense scene output"
        ]

    elif "romance" in user_input_lower or "love" in user_input_lower:
        steps = [
            "Establish relationship context",
            "Build emotional connection",
            "Introduce tension or misunderstanding",
            "Develop key interaction",
            "Finalize romantic scene output"
        ]

    elif "horror" in user_input_lower or "fear" in user_input_lower:
        steps = [
            "Set eerie environment",
            "Introduce unknown threat",
            "Build suspense",
            "Trigger fear event",
            "Finalize horror scene output"
        ]

    else:
        # fallback (general storytelling)
        steps = [
            "Define core concept",
            "Establish characters",
            "Build central conflict",
            "Develop interaction",
            "Finalize scene output"
        ]

    # ---------- Time Scheduling ----------
    plan = f"\n{date} Plan:\n\n"

    base_hour = 18  # 6:00 PM start
    minute_gap = 10

    for i, step in enumerate(steps):
        total_minutes = i * minute_gap
        hour = base_hour + (total_minutes // 60)
        minute = total_minutes % 60

        time_str = f"{hour}:{minute:02d} PM"
        plan += f"{time_str} → {step} for \"{title}\"\n"

    return plan