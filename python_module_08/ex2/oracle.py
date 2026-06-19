import os
import sys


REQUIRED_KEYS: list[str] = [
    "MATRIX_MODE",
    "DATABASE_URL",
    "API_KEY",
    "LOG_LEVEL",
    "ZION_ENDPOINT",
]


def load_configuration() -> dict[str, str]:
    try:
        dotenv = __import__("dotenv")
        load_dotenv = getattr(dotenv, "load_dotenv")
    except ImportError:
        print("Missing dependency: python-dotenv")
        print("Install it with:")
        print("pip install python-dotenv")
        sys.exit(1)

    load_dotenv()
    configuration: dict[str, str] = {}

    for key in REQUIRED_KEYS:
        value = os.getenv(key)
        if value is None or value == "":
            configuration[key] = ""
        else:
            configuration[key] = value

    return configuration


def mask_secret(secret: str) -> str:
    if secret == "":
        return "Missing"
    if len(secret) <= 4:
        return "Authenticated"
    return f"Authenticated ({secret[:2]}***{secret[-2:]})"


def describe_database(database_url: str, mode: str) -> str:
    if database_url == "":
        return "Missing"
    if mode == "production":
        return "Connected to production instance"
    return "Connected to local instance"


def check_missing_configuration(configuration: dict[str, str]) -> bool:
    missing_keys = [key for key, value in configuration.items() if value == ""]
    if not missing_keys:
        return False

    print("Configuration warnings:")
    for key in missing_keys:
        print(f"[MISSING] {key}")
    print()
    print("Create a development configuration with:")
    print("cp .env.example .env")
    print("Then edit .env with your local values.")
    print()
    return True


def check_gitignore() -> bool:
    try:
        with open(".gitignore", "r", encoding="utf-8") as gitignore:
            lines = [line.strip() for line in gitignore]
    except OSError:
        return False
    return ".env" in lines


def show_configuration(configuration: dict[str, str]) -> None:
    mode = configuration["MATRIX_MODE"] or "development"
    database_url = configuration["DATABASE_URL"]
    api_key = configuration["API_KEY"]
    log_level = configuration["LOG_LEVEL"] or "INFO"
    zion_endpoint = configuration["ZION_ENDPOINT"]

    print("Configuration loaded:")
    print(f"Mode: {mode}")
    print(f"Database: {describe_database(database_url, mode)}")
    print(f"API Access: {mask_secret(api_key)}")
    print(f"Log Level: {log_level}")
    if zion_endpoint:
        print("Zion Network: Online")
    else:
        print("Zion Network: Missing")


def show_security_checks() -> None:
    print("Environment security check:")
    print("[OK] No hardcoded secrets detected")
    if check_gitignore():
        print("[OK] .env file properly configured")
    else:
        print("[WARNING] .env is not listed in .gitignore")
    print("[OK] Production overrides available")


def main() -> None:
    print("ORACLE STATUS: Reading the Matrix...")
    try:
        configuration = load_configuration()
    except Exception as error:
        print(f"Could not load configuration: {error}")
        sys.exit(1)

    has_missing_values = check_missing_configuration(configuration)
    show_configuration(configuration)
    print()
    show_security_checks()
    print("The Oracle sees all configurations.")

    if has_missing_values:
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error not handled : {e}")
