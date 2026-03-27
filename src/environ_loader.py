import os


def load_env(path=".env"):
    """Loads environment variables from a file into os.environ."""
    try:
        # Opening .env file
        with open(path) as f:
            for line in f:
                # Strip leading/trailing spaces
                line = line.strip()

                # Skip comments or empty lines
                if not line or line.startswith("#"):
                    continue
                # Split at the first '=' to get key and value
                key, value = line.split("=", 1)

                # Load into environment
                os.environ[key] = value
    except FileNotFoundError:
        # Do nothing
        pass
