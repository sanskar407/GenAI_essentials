import dotenv
import os
from langchain_core.prompts import PromptTemplate
import langchain_openai
dotenv.load_dotenv()
 
llm = langchain_openai.AzureChatOpenAI(
    model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("API_VERSION"),
)
 
# prompt = input("Enter a prompt:")
 
# response = llm.invoke(prompt)
# print("Answer: ", response.content)
 
 
 
topic = input("Enter a topic to get 5 points about it: ")
prompt_template = PromptTemplate.from_template(
    "Give me 5 points about the topic: {topic} in bullet points format. "
)
 
response = llm.invoke(prompt_template.format(topic=topic))
 
print("Answer: ", response.content)
 