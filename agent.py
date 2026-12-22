from ollama import chat
from tools import get_weather


def run_agent(request: str) -> str:
    messages = [
        {
            "role": "system",
            "content": "You are a travel planner. Check the weather before planning. Start each day with its rain chance and temperatures from the forecast. If the rain chance is over 50%, plan indoor activities. Label all prices as estimates.",
        },
        {"role": "user", "content": request},
    ]

    for _ in range(5):
        response = chat(
            model="qwen3.5:9b",
            messages=messages,
            tools=[get_weather],
            think=False,
        )
        messages.append(response.message)

        # No tool requested, so this is the final answer
        if not response.message.tool_calls:
            return response.message.content

        # Run each tool the model asked for
        for call in response.message.tool_calls:
            print(f"Using tool: {call.function.name} {call.function.arguments}")
            try:
                result = get_weather(**call.function.arguments)
            except Exception as error:
                result = {"error": str(error)}

            messages.append(
                {
                    "role": "tool",
                    "tool_name": call.function.name,
                    "content": str(result),
                }
            )

    return "Sorry, I couldn't finish the plan."


if __name__ == "__main__":
    print(run_agent("Plan 3 days in Tokyo. I like food and history."))