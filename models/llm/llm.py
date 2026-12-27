from collections.abc import Generator

from dify_plugin import OAICompatLargeLanguageModel
from dify_plugin.entities.model.llm import LLMResult
from dify_plugin.entities.model.message import PromptMessage, PromptMessageTool

WAFER_API_BASE = "https://pass.wafer.ai/v1"


class WaferLargeLanguageModel(OAICompatLargeLanguageModel):
    """Wafer chat models over the OpenAI-compatible Chat Completions API.

    Requests, streaming, tool calls and response parsing are the SDK base
    class's. This class only fixes the endpoint and the request mode.
    """

    def _invoke(
        self,
        model: str,
        credentials: dict,
        prompt_messages: list[PromptMessage],
        model_parameters: dict,
        tools: list[PromptMessageTool] | None = None,
        stop: list[str] | None = None,
        stream: bool = True,
        user: str | None = None,
    ) -> LLMResult | Generator:
        # `user` (Dify's end-user identifier) is not passed on to the API.
        return super()._invoke(
            model=model,
            credentials=self._wafer_credentials(credentials),
            prompt_messages=prompt_messages,
            model_parameters=model_parameters,
            tools=tools,
            stop=stop,
            stream=stream,
        )

    def validate_credentials(self, model: str, credentials: dict) -> None:
        super().validate_credentials(model, self._wafer_credentials(credentials))

    @staticmethod
    def _wafer_credentials(credentials: dict) -> dict:
        """Build the settings the base class reads, fixed to Wafer's endpoint.

        Only the API key is taken from the stored credentials. The endpoint is
        a constant, so the key is only ever sent to pass.wafer.ai.
        """
        return {
            "api_key": credentials.get("api_key"),
            "endpoint_url": WAFER_API_BASE,
            "mode": "chat",
            "function_calling_type": "tool_call",
        }
