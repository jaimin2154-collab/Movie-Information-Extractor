from dotenv import load_dotenv

load_dotenv()

from langchain_mistralai import ChatMistralAI

model = ChatMistralAI(model = "mistral-small-2506", temperature=0.4, max_tokens=40)

messages = []

print("____WELCOME____ Enter 0 to exit ")
while True : 
 prompt = input("You : ")
 messages.append(prompt)
 if prompt == "0":
       break
 response = model.invoke(prompt)
 messages.append(response.content)
 print("AI : ",response.content)

print(messages)