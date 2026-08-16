from dotenv import load_dotenv
from openai import AzureOpenAI
import os
 
load_dotenv()
 
client = AzureOpenAI(
azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
api_key=os.getenv("AZURE_OPENAI_API_KEY"),
api_version=os.getenv("API_VERSION"),
)
 
 
# Step 1 — manually build the prompt and call the API
prompt = input("Enter a Prompt:")
 
response = client.chat.completions.create(
    model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
    messages=[{"role": "user", "content": prompt}],
   )
 
answer=response.choices[0].message.content
print("Answer: ", answer )