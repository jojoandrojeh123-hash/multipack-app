TOOL = {
    "id": "security-checklist",
    "name": "Authorized Security Checklist",
    "category": "security",
    "description": "Review permission, scope, and lab-safety steps before security testing.",
}


def run():
    print("Before security work, confirm:")
    print("  - You own the system or have written authorization.")
    print("  - The target, methods, and time window are explicitly in scope.")
    print("  - Testing is isolated from production and other people's data.")
    print("  - You have a stop condition and a responsible reporting path.")