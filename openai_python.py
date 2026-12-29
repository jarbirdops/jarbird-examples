import os
from openai import OpenAI

client = OpenAI(
    base_url="https://jarbird.com/api/v1",
    api_key=os.environ["JARBIRD_API_KEY"],
    max_retries=0,
)

response = client.chat.completions.create(
    model="anthropic/claude-sonnet-5.6",
    messages=[{"role": "user", "content": "Say hello in one sentence."}],
)

print(response.choices[0].message.content)

usage = response.usage.model_dump() if response.usage else {}
if "cost" in usage:
    baseline = (usage.get("cost_details") or {}).get("baseline_cost")
    print(f"Billed: ${usage['cost']} (OpenRouter baseline: ${baseline})")
