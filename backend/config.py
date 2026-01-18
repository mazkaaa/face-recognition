import os
from typing import List, Optional

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # API
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "Face Recognition ML Engine"
    VERSION: str = "1.0.0"

    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    RELOAD: bool = True

    # Database
    DATABASE_URL: str = "sqlite:///./face_recognition.db"
    # For PostgreSQL: "postgresql://user:password@localhost/dbname"

    # Model Paths
    MODEL_DIR: str = "models/saved"
    ENCODER_PATH: str = f"{MODEL_DIR}/face_encoder.h5"
    CLASSIFIER_PATH: str = f"{MODEL_DIR}/classifier.pkl"

    # Training
    BATCH_SIZE: int = 32
    EPOCHS: int = 50
    LEARNING_RATE: float = 0.001
    EMBEDDING_SIZE: int = 128
    IMAGE_SIZE: tuple = (160, 160)

    # Face Detection
    DETECTION_CONFIDENCE: float = 0.9
    MIN_FACE_SIZE: tuple = (30, 30)

    # Recognition
    RECOGNITION_THRESHOLD: float = 0.6
    UNKNOWN_THRESHOLD: float = 0.3

    # Data
    DATA_DIR: str = "data"
    RAW_DATA_DIR: str = f"{DATA_DIR}/raw"
    PROCESSED_DATA_DIR: str = f"{DATA_DIR}/processed"

    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "logs/app.log"

    # Security
    SECRET_KEY: str = "this-is-a-secret-key-should-be-changed-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
