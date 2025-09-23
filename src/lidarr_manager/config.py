import os


LIDARR_PORT: int = 8686
SERVER_HOSTNAME: str = "apollo"
API_KEY_ENV_VAR: str = "LIDARR_API_KEY"


def _get_api_key() -> str:
    """Gets api key from env.

    :raises RuntimeError: If key is not available in env.
    """
    key = os.getenv(API_KEY_ENV_VAR)
    if not key:
        raise RuntimeError(f"No key found in {API_KEY_ENV_VAR}")

    return key
