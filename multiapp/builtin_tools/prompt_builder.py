TOOL = {
    "id": "prompt-builder",
    "name": "Prompt Builder",
    "category": "ai-tools",
    "description": "Shape a task, context, constraints, and output format into a reusable prompt.",
}


def run():
    task = input("What should the AI help with? ").strip()
    context = input("Useful context (optional): ").strip()
    constraints = input("Constraints (optional): ").strip()
    output = input("Preferred output format (optional): ").strip()
    sections = [f"Task: {task}"]
    if context:
        sections.append(f"Context: {context}")
    if constraints:
        sections.append(f"Constraints: {constraints}")
    if output:
        sections.append(f"Output format: {output}")
    print("\n" + "\n".join(sections))