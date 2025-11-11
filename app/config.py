from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List


class Settings(BaseSettings):
    # General
    environment: str = "development"
    timezone: str = "Africa/Nairobi"
    allowed_origins: List[str] = ["*"]
    debug: bool = False
    
    # Database
    db_url: str
    db_pool_size: int = 20
    db_max_overflow: int = 10
    db_echo: bool = False
    db_pool_pre_ping: bool = True
    
    # Redis
    redis_url: str
    redis_max_connections: int = 50
    
    # Security
    security_secret_key: str
    security_algorithm: str = "HS256"
    security_access_token_expire_minutes: int = 30
    security_refresh_token_expire_days: int = 7
    security_encryption_key: str
    
    # Payment - Pesapal
    payment_pesapal_key: str = ""
    payment_pesapal_secret: str = ""
    payment_pesapal_sandbox: bool = True
    payment_pesapal_callback_url: str = ""
    
    # Payment - M-PESA
    payment_mpesa_consumer_key: str = ""
    payment_mpesa_consumer_secret: str = ""
    payment_mpesa_shortcode: str = ""
    payment_mpesa_passkey: str = ""
    payment_mpesa_sandbox: bool = True
    payment_mpesa_allowed_ips: List[str] = Field(default_factory=list)
    
    # Notifications
    notification_fcm_credentials_path: str = ""
    notification_sms_api_key: str = ""
    notification_sms_username: str = ""
    
    rate_limit_per_minute: int = 60
    rate_limit_burst: int = 10
    
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=False)
    
    @field_validator("environment")
    def validate_environment(cls, v):
        allowed = ["development", "staging", "production"]
        if v not in allowed:
            raise ValueError(f"Environment must be one of {allowed}")
        return v


settings = Settings()
