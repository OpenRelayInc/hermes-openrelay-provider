# OpenRelay provider for Hermes Agent

Adds [OpenRelay](https://openrelay.inc) as a model provider in
[Hermes Agent](https://github.com/NousResearch/hermes-agent): pick **OpenRelay** in `hermes model`,
or run `hermes chat --provider openrelay`.

OpenRelay serves open models through an OpenAI-compatible API at `https://inference.openrelay.inc/v1`.
OpenRelay maintains this plugin. It is not affiliated with Nous Research.

## Install

```sh
hermes plugins install openrelay-provider
```

## Configure

1. Sign up at [app.openrelay.inc](https://app.openrelay.inc) and create an API key (keys start with `or_`).
   Accounts are prepaid: add a deposit before the first call.
2. Add the key to `~/.hermes/.env`:

   ```sh
   OPENRELAY_API_KEY=or_your_key
   ```

3. Pick **OpenRelay** in `hermes model`, or run:

   ```sh
   hermes chat --provider openrelay --model openrelay/kimi-k3.1-pro
   ```

Set `OPENRELAY_BASE_URL` only to send requests somewhere other than `https://inference.openrelay.inc/v1`,
such as your own proxy.

## Models

The picker shows this fixed list. Every model supports tool calling, structured output and streaming,
and caches prompt prefixes automatically. The first entry is the default.

| Model | Context (tokens) | Input | USD per 1M tokens: input / cached input / output |
|---|---|---|---|
| `openrelay/kimi-k3.1-pro` | 262,144 | text, images | 0.24 / 0.20 / 7.00 |
| `openrelay/deepseek-v4.1-flash` | 393,216 | text, images (JPEG, PNG, GIF, WebP) | 0.035 / 0.01 / 0.33 |
| `openrelay/glm-5.3-flash` | 262,144 | text, images | 0.045 / 0.009 / 0.18 |
| `openrelay/gemma-4-31b` | 256,000 | text | 0.07 / 0.007 / 0.30 |

Auxiliary tasks (context compression, summaries, vision) use `openrelay/deepseek-v4.1-flash`.

Current prices are on [Pricing](https://docs.openrelay.inc/docs/inference/pricing) and models on
[Models](https://docs.openrelay.inc/docs/inference/models).

## Reasoning

Hermes's reasoning setting (`/reasoning`, `agent.reasoning_effort`) is sent as `reasoning_effort`:

| Hermes level | Sent |
|---|---|
| `none` or reasoning disabled | `none` |
| `minimal`, `low` | `low` |
| `medium` (the Hermes default) | nothing, so the model uses its default |
| `high` | `high` |
| `xhigh`, `max` | `max` |

Kimi K3.1 Pro and DeepSeek V4.1 Flash reason by default and follow every level. GLM-5.3-Flash always
reasons and ignores the setting. Gemma 4 31B does not reason by default; any level other than `none`
turns reasoning on. Reasoning text comes back in `reasoning_content`.

## Security and footprint

- **Network:** Hermes sends your requests, including prompts, tool definitions and any images in
  them, to `https://inference.openrelay.inc` (or to `OPENRELAY_BASE_URL` when you set it) with your
  `OPENRELAY_API_KEY`. The plugin itself makes no network calls.
- **Code:** the plugin registers one provider profile. It adds no tools, hooks or middleware, runs no
  shell commands or background processes, reads and writes no files, and has no Python dependencies.
- **Credentials:** Hermes holds the key. The plugin only declares the variable name.
- **Telemetry:** none.

## Compatibility

Requires Hermes `>=0.23.5`.

## Changelog

- **1.0.0:** first release.

## License

MIT
