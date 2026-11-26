"""Domain types for the example feature."""

from dataclasses import dataclass
from enum import StrEnum


class ExampleStatus(StrEnum):
    """Lifecycle status of an example task item."""

    PENDING = "pending"
    COMPLETED = "completed"


@dataclass
class ExampleItem:
    """In-memory representation of an example item."""

    id: str
    title: str
    description: str
    status: ExampleStatus = ExampleStatus.PENDING
