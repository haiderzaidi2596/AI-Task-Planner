import datetime


def reflection(response):
    if len(response) < 5:
        return "Response too short. Regenerating..."
    return response


def planner(task):
    steps = [
        "Analyze task",
        "Generate schedule",
        "Review final output"
    ]
    return steps


def tool_use():
    return f"Current Time: {datetime.datetime.now()}"


def main():
    task = input("Enter your task: ")

    print("\nPlanning Steps:")

    for step in planner(task):
        print("-", step)

    tool_result = tool_use()

    response = f"\nTask completed for: {task}\n{tool_result}"

    final_response = reflection(response)

    print("\nFinal Output:")
    print(final_response)


if __name__ == "__main__":
    main()