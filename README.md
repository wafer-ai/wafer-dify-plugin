# Wafer

A model provider plugin for [Dify](https://dify.ai). It adds the chat models that [Wafer](https://wafer.ai) serves, through Wafer's OpenAI-compatible Chat Completions API.

- Source repository: https://github.com/wafer-ai/wafer-dify-plugin
- Contact: support@wafer.ai
- Wafer documentation: https://docs.wafer.ai/serverless

## Requirements

- A Wafer API key. Sign in at https://app.wafer.ai to create one.
- Network: your Dify instance must be able to reach `https://pass.wafer.ai` over HTTPS (port 443). The plugin connects to no other host.

## Setup

1. In Dify, open **Plugins**, find **Wafer** in the Marketplace and install it.
2. Open **Settings > Model Provider** and select **Wafer**.
3. Paste your Wafer API key and save.

When you save, the plugin checks the key by sending one short chat request to Wafer. If Wafer rejects the request, Dify shows the error that Wafer returned.

The base URL is fixed to `https://pass.wafer.ai/v1`. There is nothing else to configure.

## Usage

Select a Wafer model wherever Dify asks for a model: in a chatbot, an agent, or the LLM node of a workflow or chatflow.

The plugin supports streaming, tool calling, structured output, and image input on the models that Dify marks with the vision feature.

## Models

The model IDs are the ones Wafer's API returns from `GET https://pass.wafer.ai/v1/models`:

- `GLM-5.3`
- `GLM-5.3-Flash`
- `GLM-5.4`
- `GLM-5.2`
- `Kimi-K3.1-Pro`
- `Kimi-K3.1-Pro-US`
- `Kimi-K3`
- `DeepSeek-V4.1-Flash`
- `DeepSeek-V4.1-Flash-1214`
- `DeepSeek-V4.1-Flash-1017`
- `DeepSeek-V4-Pro`
- `DeepSeek-V4-Flash-0731-Fast`
- `Qwen4-35B-A3B`
- `Qwen3.8-27B`
- `Ergo`

Wafer's model catalog describes each model: https://docs.wafer.ai/serverless/models

## Model parameters

- **Temperature**, **Top P**, **Presence Penalty**, **Frequency Penalty**.
- **Max Tokens**: the most tokens the model may generate. Reasoning tokens count toward it.
- **Reasoning Effort**: each model offers the values that its entry in Wafer's model list gives. When this is not set, the model's default applies.
- **Response Format**: leave unset for plain text. `json_object` returns a JSON object. `json_schema` returns JSON that follows the schema in the **JSON Schema** parameter.

Wafer's Chat Completions reference explains these fields: https://docs.wafer.ai/serverless/chat-completions

## Privacy

See [PRIVACY.md](PRIVACY.md).

## Support

Email support@wafer.ai, or open an issue in the source repository.
