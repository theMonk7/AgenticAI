from openai import OpenAI

local = OpenAI(
    base_url="http://localhost:11434/v1", api_key="ollama"
)  # key is ignored but required
resp = local.chat.completions.create(
    model="llama3:latest",
    messages=[
        {
            "role": "system",
            "content": "Classify the ticket as hardware, software or access. Reply with one word.",
        },
        {
            "role": "user",
            "content": "I can't log in to the VPN after the password reset.",
        },
    ],
)
print("we start here")
print(resp.choices[0].message.content, resp.usage)
print("this is done")
