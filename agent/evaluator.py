from config.settings import MAX_LINES

def evaluate_output(output):
    
    if not output:
        return False, "Empty output"
    
    if "Context" in output or "Reference" in output:
        return False, "Leaked prompt"
    
    lines = output.strip().split("\n")
    
    if len(lines) > MAX_LINES:
        output = "\n".join(lines[:MAX_LINES])
    
    if len(lines) < 4:
        return False, "Too short"
    
    return True, output