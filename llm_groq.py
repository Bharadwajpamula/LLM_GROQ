
from langchain_groq import ChatGroq

import os
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model = "openai/gpt-oss-20b", api_key = os.getenv("GROQ_API"), temperature=0)

inputPrompt = input("Ask your question: ")
prompt = model.invoke(inputPrompt)

# prompt = model.invoke("explain Database in single line?")
# prompt = model.invoke("when did MS Dhoni announced his retirement?")

print(prompt.content)