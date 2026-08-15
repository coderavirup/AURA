from modules.task_manager import process_task_request


def run_agent(prompt):

    if not prompt:
        return "Please tell me what you want me to do."

    prompt = prompt.strip()

    result = process_task_request(prompt)

    if result:
        return result

    return "I couldn't determine how to complete that task."