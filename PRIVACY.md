# Privacy

This page describes what the Wafer plugin for Dify does with data.

## What the plugin sends, and where

When a Dify app or workflow runs a Wafer model, the plugin sends that request to Wafer's API at `https://pass.wafer.ai` over HTTPS. The request contains:

- the prompts and messages of the request, and any files attached to them (images),
- the settings of the request: the model, its parameters, and any tool definitions,
- your Wafer API key, in the `Authorization` header.

When you save your API key, the plugin sends one short chat request to the same API, with the key, to check it. It also reads Wafer's public model list at `https://pass.wafer.ai/v1/models`; that request carries no key and no user data.

The plugin does not send data to any other service or third party.

## What the plugin collects and stores

Nothing. The plugin does not collect, store or log prompts, files, responses or API keys. It receives your API key from Dify with each request and does not keep it.

## How Wafer handles data

How Wafer handles the data it receives is described in Wafer's privacy policy: https://www.wafer.ai/privacy
