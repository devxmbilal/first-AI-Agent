# import os
# from dotenv import load_dotenv
# from google import genai

# # Load API Key
# load_dotenv()
# api_key = os.getenv("GEMINI_API_KEY")

# client = genai.Client(api_key=api_key)

# # ----------- BASIC AI AGENT CLASS -------------
# class AIAgent:
#     def __init__(self, model="gemini-pro"):
#         self.model = model

#     def ask(self, prompt):
#         response = client.models.generate_content(
#             model=self.model,
#             contents=prompt
#         )
#         return response.text


# # ----------- TEST THE AGENT -------------
# if __name__ == "__main__":
#     agent = AIAgent()
# #     reply = agent.ask("Hello agent, tum kia kaam kar sakte ho?")
# #     print("\n🤖 Agent Response:\n", reply)
#  while True:
#     reply = input("User: ")
#     response = agent.ask(query)
#     print("Agent:", response)


import google.generativeai as genai
import os
from dotenv import load_dotenv

# Env variables load karein

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Check karein ke key load hui hai ya nahi
if not api_key:
    print("Error: API Key load nahi hui. .env file check karein.")
else:
    print(f"API Key Found: {api_key[:5]}...*****")
    
    # try:
    #     genai.configure(api_key=api_key)
    #     print("\nAvailable Models dhoond raha hoon...")
        
    #     found_any = False
    #     for m in genai.list_models():
    #         if 'generateContent' in m.supported_generation_methods:
    #             print(f"- {m.name}")
    #             found_any = True
        
    #     if not found_any:
    #         print("\nError: Koi model nahi mila! (Shayad API key kisi aur service ki hai)")
            
    # except Exception as e:
    #     # print(f"\nConnection Error: {e}")
# 1. Configuration setup karein
genai.configure(api_key=api_key)

# 2. Model setup karein
# "gemini-1.5-flash" fast hai, aap "gemini-pro" bhi use kar sakte hain
model = genai.GenerativeModel('gemini-2.5-flash')

# 3. Chat session start karein (Taki purani baatein yaad rahein)
chat_session = model.start_chat(history=[])

def ai_agent(prompt):
    try:
        # Gemini mein message send karne ka tareeqa
        response = chat_session.send_message(prompt)
        return response.text
    except Exception as e:
        return f"Error: {e}"

print("AI Agent Ready! (Type 'quit' to exit)")

while True:
    query = input("User: ")
    
    if query.lower() in ['quit', 'exit']:
        break
        
    response = ai_agent(query)
    print("Agent:", response)
    print("-" * 20)