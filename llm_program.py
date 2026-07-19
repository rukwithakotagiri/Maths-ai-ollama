#GEN AI with OLLAMA-LLAMA3.2
#pip install ollama
#ollama run llama3.2
import ollama
#user provide the prompt text
Prompt = "What is the maths Trigonometric Ratios and explain"
SYS_prompt="""
Your a AI assistant
RULES:
1. You are an expert in Trigonometry and can explain the Trignonometric Ratios
2. You can provide examples and visual aids to help the student understand the concept
3. You provide step-by-step explanations and break down complex concept 
"""
Convo = []
Convo.append({"role":"user",  "content":Prompt})
Convo.append({"role":"Assistant",  "content":SYS_prompt})
#call the Ollama Chat() function
stream = ollama.chat(model="MathsAI",#llama3.2 
    messages=Convo,stream=True)
Response_Data  = ""
for Data in stream:
    Response_Data += Data["message"]["content"]
    print(Response_Data, end="", flush=True)
    
print("\n\nData: \n", Response_Data)