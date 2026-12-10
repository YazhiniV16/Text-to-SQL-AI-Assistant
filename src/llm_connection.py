
import ollama

# Select the AI model
MODEL_NAME = "qwen2.5:3b"

# Send a question to the AI model
response = ollama.chat(
    model=MODEL_NAME,
    messages=[
        {
            "role": "user",
            "content": "Explain SQL in simple words."
        }
    ]
)

# Display AI response
print("\nAI RESPONSE:")
print(response["message"]["content"])
