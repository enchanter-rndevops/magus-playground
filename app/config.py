import os

from pydantic_settings import BaseSettings

# .envの値を取得する。
# ここにあるフィールドと.envにあるフィールドが一致していないと、エラーになる。
# 
class Settings(BaseSettings):

    aws_region: str

    db_host: str
    db_port: int = 3306
    db_name: str
    db_user: str
    db_password: str
    db_iam_auth: bool

    aws_config_file : str
    aws_shared_credentials_file : str

    class Config:
        env_file = ".env"

settings = Settings()

os.environ["AWS_CONFIG_FILE"] = settings.aws_config_file
os.environ["AWS_SHARED_CREDENTIALS_FILE"] = (
    settings.aws_shared_credentials_file
)
