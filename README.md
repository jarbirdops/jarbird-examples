# Jarbird Examples

Minimal drop-in examples for calling [Jarbird](https://jarbird.com) from standard SDKs and coding agents.

Jarbird routes native Anthropic Messages, OpenAI Responses, and OpenRouter-compatible Chat Completions across independent, free-market inference providers. You save up to 80% compared to standard API rates, and billing never exceeds the equivalent OpenRouter list price.

## Endpoints

| API | Base URL | Auth |
| --- | --- | --- |
| OpenAI Chat Completions & Responses | `https://jarbird.com/api/v1` | `Authorization: Bearer $JARBIRD_API_KEY` |
| Native Anthropic Messages | `https://jarbird.com/anthropic` | `x-api-key: $JARBIRD_API_KEY` + `anthropic-version` |
| Public model list (no key needed) | `https://jarbird.com/api/v1/models` | None |

Fetch exact non-batch model IDs from `GET https://jarbird.com/api/v1/models` before wiring a client. Current examples use `anthropic/claude-sonnet-5.6` and `openai/gpt-6.2-sol`.

## Quick start by tool

### Claude Code (no proxy required)

```bash
export ANTHROPIC_BASE_URL="https://jarbird.com/anthropic"
export ANTHROPIC_API_KEY="jb-..."
claude
```

### Codex CLI / OpenAI-compatible CLIs

```bash
export OPENAI_BASE_URL="https://jarbird.com/api/v1"
export OPENAI_API_KEY="jb-..."
```

### Python (OpenAI SDK)

See [`openai_python.py`](./openai_python.py):

```bash
pip install openai
export JARBIRD_API_KEY="jb-..."
python3 openai_python.py
```

### Python (Native Anthropic SDK)

See [`anthropic_python.py`](./anthropic_python.py):

```bash
pip install anthropic
export JARBIRD_API_KEY="jb-..."
python3 anthropic_python.py
```

### Node.js / TypeScript

See [`openai_node.mjs`](./openai_node.mjs):

```bash
npm install openai
export JARBIRD_API_KEY="jb-..."
node openai_node.mjs
```

### cURL

See [`curl_chat.sh`](./curl_chat.sh):

```bash
export JARBIRD_API_KEY="jb-..."
bash curl_chat.sh
```

### LiteLLM & OpenCode

- [`litellm_config.yaml`](./litellm_config.yaml) routes LiteLLM through `https://jarbird.com/api/v1`.
- [`opencode_config.json`](./opencode_config.json) adds Jarbird as an OpenAI-compatible provider in OpenCode.

## Checking what you paid

On non-streaming responses, compare `usage.cost` (what Jarbird billed) against `usage.cost_details.baseline_cost` (OpenRouter list price). Live route evidence is published at [jarbird.com/evidence/](https://jarbird.com/evidence/).

## Privacy and sensitive prompts

Jarbird logs request metadata only, while cheaper independent providers may see or log prompts and responses. For sensitive calls:

- Send `X-Jarbird-ZDR: true` or `X-Jarbird-Data-Collection: deny` on any endpoint to route strictly through OpenRouter at list price.
- Detected secrets automatically route to OpenRouter by default, or you can enable reversible in-memory secret masking (`X-Jarbird-Mask-Secrets: true`).

Full details: [jarbird.com/safety/](https://jarbird.com/safety/)

## Links

- Documentation: [jarbird.com/docs/](https://jarbird.com/docs/)
- Pricing & calculator: [jarbird.com/pricing/](https://jarbird.com/pricing/)
- Live routing evidence: [jarbird.com/evidence/](https://jarbird.com/evidence/)
- OpenAPI 3.1 spec: [jarbird.com/openapi.json](https://jarbird.com/openapi.json)

Maintained by HyperNitro LLC.
