
import os
from dotenv import load_dotenv

load_dotenv()


MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "gpt-4o-mini"
)

MODEL_VERSION = os.getenv(
    "MODEL_VERSION",
    "v1"
)

TEMPERATURE = float(
    os.getenv(
        "TEMPERATURE",
        "0"
    )
)

OPENAI_API_KEY = os.getenv(
    "OPENAI_API_KEY"
)
