import os
import anthropic

# Uses Jarbird's native Anthropic Messages endpoint (no local proxy needed).
client = anthropic.Anthropic(
    base_url="https://jarbird.com/anthropic",
    api_key=os.environ["JARBIRD_API_KEY"],
    max_retries=0,
)

message = client.messages.create(
    model="anthropic/claude-sonnet-5.6",
    max_tokens=256,
    messages=[{"role": "user", "content": "Say hello in one sentence."}],
)

print(message.content[0].text)
