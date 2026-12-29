from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Read from environment variables, or from a .env file (see .env.example)."""

    # hide_input_in_errors keeps secrets out of the terminal when a setting is
    # missing; extra="ignore" lets .env hold settings the app no longer uses.
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
        hide_input_in_errors=True,
    )

    OPENAI_API_KEY: str = Field(min_length=1)
    OPENAI_MODEL: str = Field(default="gpt-6-luna", min_length=1)
    MONGO_URI: str = Field(min_length=1)
    Mongo_DB: str = Field(default="phrasal_verbs", min_length=1)
    FIREBASE_SA_KEY_PATH: str = "./serviceAccountKey.json"


settings = Settings()
