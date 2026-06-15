from typing import Literal

from pydantic import BaseModel, Field, field_validator


class WishSubmission(BaseModel):
    visitor_name: str = Field(
        min_length=2,
        max_length=40,
        description="Ім'я відвідувача, який залишає побажання.",
    )
    relation: Literal["classmate", "teacher", "friend", "guest"]
    message: str = Field(
        min_length=8,
        max_length=280,
        description="Текст побажання студентові.",
    )
    rating: int = Field(
        ge=1,
        le=5,
        description="Рівень підтримки за шкалою від 1 до 5.",
    )

    @field_validator("visitor_name", "message", mode="before")
    @classmethod
    def normalize_text(cls, value: str) -> str:
        if isinstance(value, str):
            return " ".join(value.split())
        return value
