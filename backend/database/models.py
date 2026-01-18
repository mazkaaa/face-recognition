import json
from datetime import datetime

import numpy as np
from sqlmodel import Field, SQLModel


class Person(SQLModel, table=True):
    """Person/User entity"""

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True, nullable=False, unique=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    is_active: bool = Field(default=True)

    def __repr__(self):
        return f"<Person(name='{self.name}')>"


class FaceEmbedding(SQLModel, table=True):
    """Face embedding storage"""

    id: int | None = Field(default=None, primary_key=True)
    person_id: int = Field(index=True, nullable=False)
    embedding: str = Field(nullable=False)  # JSON array of floats
    image_path: str | None = Field(default=None)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    def get_embedding_array(self):
        """Convert JSON string to numpy array"""
        return np.array(json.loads(self.embedding))

    def set_embedding_array(self, embedding_array):
        """Convert numpy array to JSON string"""
        self.embedding = json.dumps(embedding_array.tolist())


class RecognitionLog(SQLModel, table=True):
    """Log of face recognition events"""

    id: int | None = Field(default=None, primary_key=True)
    person_id: int | None = Field(default=None, index=True)
    confidence: float = Field(nullable=False)
    is_recognized: bool = Field(nullable=False)
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    image_path: str | None = Field(default=None)
    meta_data: str | None = Field(default=None)  # JSON string for additional info

    def __repr__(self):
        return f"<RecognitionLog(person_id={self.person_id}, confidence={self.confidence})>"
