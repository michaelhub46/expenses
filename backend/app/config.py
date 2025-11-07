from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    mongodb_uri: str
    database_name: str = "recruiting"
    spend_collection: str = "spend"
    vendor_collection: str = "vendor"
    
    class Config:
        env_file = ".env"


settings = Settings()
