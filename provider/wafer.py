from collections.abc import Mapping

import requests
from dify_plugin import ModelProvider
from dify_plugin.entities.model import ModelType

MODELS_URL = "https://pass.wafer.ai/v1/models"
DEFAULT_VALIDATION_MODEL = "DeepSeek-V4.1-Flash"


class WaferModelProvider(ModelProvider):
    def validate_provider_credentials(self, credentials: Mapping) -> None:
        """Check the API key with one short chat completion request.

        Wafer's model list is public, so listing models would not prove that a
        key can run a model. The check is the one the OpenAI-compatible base
        class makes: a short chat request, authenticated with the key. A key
        that fails raises CredentialsValidateFailedError.
        """
        model_instance = self.get_model_instance(ModelType.LLM)
        model = self._select_validation_model(
            [m.model for m in model_instance.predefined_models()]
        )
        model_instance.validate_credentials(model=model, credentials=dict(credentials))

    @staticmethod
    def _select_validation_model(predefined: list[str]) -> str:
        """Pick a model that Wafer serves now, so that a retired model does not
        make a valid key fail the check. The list request carries no key."""
        try:
            response = requests.get(MODELS_URL, timeout=10)
            response.raise_for_status()
            available = {m["id"] for m in response.json()["data"]}
        except Exception:
            return DEFAULT_VALIDATION_MODEL

        for model in [DEFAULT_VALIDATION_MODEL, *predefined]:
            if model in available:
                return model
        return DEFAULT_VALIDATION_MODEL
