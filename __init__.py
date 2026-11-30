"""OpenRelay model provider for Hermes Agent: https://inference.openrelay.inc/v1."""

from typing import Any

from providers import register_provider
from providers.base import ProviderProfile

# Hermes reasoning level -> the ``reasoning_effort`` value OpenRelay accepts (none, low, high, max).
# ``medium``, Hermes's default level, is left out on purpose: no field is sent, so each model
# runs at its own default.
_REASONING_EFFORT = {
    "none": "none",
    "minimal": "low",
    "low": "low",
    "high": "high",
    "xhigh": "max",
    "max": "max",
    "ultra": "max",
}


class OpenRelayProfile(ProviderProfile):
    """Sends Hermes's reasoning setting as the top-level ``reasoning_effort``.

    Overriding this hook also keeps auxiliary calls from sending the generic
    ``extra_body.reasoning`` object, which OpenRelay does not document.
    """

    def build_api_kwargs_extras(
        self, *, reasoning_config: dict | None = None, **context: Any
    ) -> tuple[dict[str, Any], dict[str, Any]]:
        if not isinstance(reasoning_config, dict):
            return {}, {}
        if reasoning_config.get("enabled") is False:
            return {}, {"reasoning_effort": "none"}
        effort = _REASONING_EFFORT.get(str(reasoning_config.get("effort") or "").strip().lower())
        return ({}, {"reasoning_effort": effort}) if effort else ({}, {})


openrelay = OpenRelayProfile(
    name="openrelay",
    display_name="OpenRelay",
    description="OpenRelay (open models through an OpenAI-compatible API)",
    signup_url="https://app.openrelay.inc",
    env_vars=("OPENRELAY_API_KEY", "OPENRELAY_BASE_URL"),
    base_url="https://inference.openrelay.inc/v1",
    auth_type="api_key",
    # inference.openrelay.inc does not serve GET /v1/models, so the picker uses the list below
    # and `hermes doctor` skips its /models probe.
    supports_model_listing=False,
    supports_health_check=False,
    default_aux_model="openrelay/deepseek-v4.1-flash",
    fallback_models=(
        "openrelay/kimi-k3.1-pro",
        "openrelay/deepseek-v4.1-flash",
        "openrelay/glm-5.3-flash",
        "openrelay/gemma-4-31b",
    ),
    model_capabilities={
        "openrelay/kimi-k3.1-pro": {
            "supports_tools": True,
            "supports_vision": True,
            "supports_reasoning": True,
            "context_window": 262144,
        },
        "openrelay/deepseek-v4.1-flash": {
            "supports_tools": True,
            "supports_vision": True,
            "supports_reasoning": True,
            "context_window": 393216,
        },
        "openrelay/glm-5.3-flash": {
            "supports_tools": True,
            "supports_vision": True,
            "supports_reasoning": True,
            "context_window": 262144,
        },
        "openrelay/gemma-4-31b": {
            "supports_tools": True,
            "supports_vision": False,
            "supports_reasoning": True,
            "context_window": 256000,
        },
    },
)

register_provider(openrelay)
