from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

response = client.responses.create(
    model='gpt-4o-mini',
    input="hello, how are you?"
)

print(response)