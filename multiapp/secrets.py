"""Access provider credentials without writing them to the toolkit config."""

from __future__ import annotations

import os


_SERVICE_NAME = "multiapp-toolkit"
_NVIDIA_USERNAME = "nvidia-api-key"


def get_nvidia_api_key() -> str | None:
    environment_key = os.environ.get("NVIDIA_API_KEY")
    if environment_key:
        return environment_key
    return _keyring_call("get_password", _SERVICE_NAME, _NVIDIA_USERNAME)


def set_nvidia_api_key(api_key: str) -> None:
    if not api_key.strip():
        raise ValueError("The NVIDIA API key cannot be empty.")
    _keyring_call("set_password", _SERVICE_NAME, _NVIDIA_USERNAME, api_key)


def remove_nvidia_api_key() -> bool:
    if _keyring_call("get_password", _SERVICE_NAME, _NVIDIA_USERNAME) is None:
        return False
    _keyring_call("delete_password", _SERVICE_NAME, _NVIDIA_USERNAME)
    return True


def _keyring_call(operation: str, *args):
    try:
        import keyring
        from keyring.errors import KeyringError
    except ImportError as error:
        raise RuntimeError("Credential storage is unavailable. Reinstall MultiApp with: python -m pip install .") from error

    try:
        keyring.get_keyring()
        if operation != "get_password":
            keyring.get_password(_SERVICE_NAME, _NVIDIA_USERNAME)
        return getattr(keyring, operation)(*args)
    except KeyringError as error:
        raise RuntimeError(
            f"Could not access the OS credential store: {error}. "
            "You can use the NVIDIA_API_KEY environment variable instead."
        ) from error