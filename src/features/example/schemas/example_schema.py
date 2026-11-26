"""Pydantic v2 validation schemas for the example feature."""

from pydantic import BaseModel, ConfigDict, Field

from features.example.types.example_types import ExampleStatus


class ExampleCreateSchema(BaseModel):
    """Input validation schema when creating an example item."""

    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(
        min_length=2,
        max_length=80,
        description="Tiêu đề công việc (từ 2 đến 80 ký tự)",
    )
    description: str = Field(
        default="",
        max_length=240,
        description="Mô tả ngắn gọn (tối đa 240 ký tự)",
    )


class ExampleItemSchema(BaseModel):
    """Serialized representation of an example item."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str
    description: str = ""
    status: ExampleStatus = ExampleStatus.PENDING
