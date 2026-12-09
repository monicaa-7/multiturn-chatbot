from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq()
messages=[
        { "role": "system", "content": "You are a patient python  assistant. Answer the user's questions clearly and concisely." }
        ]
while True:
    user_input = input(">>> ")
    if user_input.lower() == "exit":
        print("Chat ended!")
        break
    messages.append({ "role": "user", "content": user_input })
    resp=client.chat.completions.create(
    model="openai/gpt-oss-120b", 
        messages=messages,  
        max_tokens=500,
        top_p=0.9,
        temperature=0.7
        )
    messages.append({ "role": "assistant", "content": resp.choices[0].message.content })
    print(resp.choices[0].message.content)
