from dotenv import load_dotenv
from groq import Groq
load_dotenv(override=True)
# The client reads GROQ_API_KEY from your environment.
client = Groq()

# Send a question to the model.
response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": "Explain RAG in two simple sentences."
        }
    ]
)

# Print the model's response.
print(response.choices[0].message.content)