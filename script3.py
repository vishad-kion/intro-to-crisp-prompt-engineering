from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

MODEL = "gpt-5-nano"

MODEL_INSTRUCTIONS = (
    "You are a helpful AI assistant for beginners. "
    "Be friendly, concise, and use simple language."
)

user_task_as_crisp = """C: The student is in 10th grade and learning basic biology.
R: Act as a friendly biology tutor.
I: Explain what cellular respiration is.
S: Use 6 bullet points, each 1–2 sentences, avoid technical jargon, include one real-world example.
P: After the bullets, ask if the student wants a short quiz or a diagram explanation.
"""

response = client.responses.create(
    model=MODEL,
    instructions=MODEL_INSTRUCTIONS,
    input=user_task_as_crisp,
)

print(response.output_text)