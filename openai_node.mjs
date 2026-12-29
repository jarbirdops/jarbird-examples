import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://jarbird.com/api/v1",
  apiKey: process.env.JARBIRD_API_KEY,
  maxRetries: 0,
});

const response = await client.chat.completions.create({
  model: "openai/gpt-6.2-sol",
  messages: [{ role: "user", content: "Say hello in one sentence." }],
});

console.log(response.choices[0].message.content);
