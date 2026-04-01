import json
import pandas as pd
import openai
import os
from openai import AzureOpenAI
import dotenv
from dotenv import load_dotenv

load_dotenv()

AZURE_ENDPOINT = os.getenv("AZURE_ENDPOINT")
API_KEY = os.getenv("API_KEY")
API_VERSION = os.getenv("API_VERSION")
MODEL_ID = os.getenv("MODEL_ID")
#MODEL = "gpt-4o"
MODEL = MODEL_ID

client = AzureOpenAI(
    azure_endpoint=AZURE_ENDPOINT, api_key=API_KEY, api_version=API_VERSION
)

input_messages = [{"role": "user", "content": "Write only one line on Agentic AI"}]

response = client.chat.completions.create(
    model=MODEL,
    messages=input_messages,
)

print(response.choices[0].message.content)
