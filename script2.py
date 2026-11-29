from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

def build_crisp_prompt(context, role, instructions, specifications, post_checks):
    return (
        f"C: {context}\n"
        f"R: {role}\n"
        f"I: {instructions}\n"
        f"S: {specifications}\n"
        f"P: {post_checks}\n"
    )

crisp_prompt = build_crisp_prompt(
    context="The learner is a beginner and wants a simple explanation.",
    role="Act as a friendly tutor.",
    instructions="Explain what prompt engineering is and why CRISP helps.",
    specifications="Use 6 bullet points, each 1–2 sentences, no jargon, include one example prompt.",
    post_checks="Verify you used exactly 6 bullets and included one example prompt."
)

response = client.responses.create(
    model="gpt-5-nano",
    input=crisp_prompt
)

print(response.output_text)