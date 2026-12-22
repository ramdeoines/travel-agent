from ollama import chat

response = chat(
    model="qwen3.5:9b",
    messages=[
        {"role": "system", "content": "You are a helpful travel planner."},
        {"role": "user", "content": "Suggest 3 things to do in Tokyo."},
    ],
    think=False,
)

print(response.message.content)