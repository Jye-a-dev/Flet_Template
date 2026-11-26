"""Reactive state and business logic for the example feature."""

from collections.abc import Callable
from uuid import uuid4

from features.example.api.example_api import create_example_api
from features.example.schemas.example_schema import ExampleCreateSchema
from features.example.types.example_types import ExampleItem, ExampleStatus


class ExampleService:
    """Manages example items and notifies subscribed UI controls."""

    def __init__(self) -> None:
        self._items: list[ExampleItem] = [
            ExampleItem(
                id="1",
                title="Khởi tạo kiến trúc Flet Production-ready",
                description="Tách rõ Thin Pages, Feature Modules, Pydantic v2 và httpx async.",
                status=ExampleStatus.COMPLETED,
            ),
            ExampleItem(
                id="2",
                title="Thêm feature mới trong src/features/",
                description="Mỗi thành viên phụ trách một thư mục nghiệp vụ độc lập.",
                status=ExampleStatus.PENDING,
            ),
        ]
        self._listeners: list[Callable[[list[ExampleItem]], None]] = []

    @property
    def items(self) -> list[ExampleItem]:
        """Return a shallow copy of current items."""
        return list(self._items)

    def subscribe(self, listener: Callable[[list[ExampleItem]], None]) -> None:
        """Subscribe to item list updates."""
        if listener not in self._listeners:
            self._listeners.append(listener)

    def unsubscribe(self, listener: Callable[[list[ExampleItem]], None]) -> None:
        """Unsubscribe from item list updates."""
        if listener in self._listeners:
            self._listeners.remove(listener)

    def _notify(self) -> None:
        snapshot = self.items
        for listener in list(self._listeners):
            listener(snapshot)

    async def add_item(self, title: str, description: str) -> ExampleItem:
        """Validate via Pydantic v2, call async API (fallback local), and update state."""
        validated = ExampleCreateSchema(title=title, description=description)

        # Attempt remote API call; gracefully fall back to local state in template demo mode.
        api_result = await create_example_api(validated)
        if api_result.success and api_result.data is not None:
            new_item = ExampleItem(
                id=api_result.data.id,
                title=api_result.data.title,
                description=api_result.data.description,
                status=api_result.data.status,
            )
        else:
            new_item = ExampleItem(
                id=str(uuid4()),
                title=validated.title,
                description=validated.description,
                status=ExampleStatus.PENDING,
            )

        self._items.insert(0, new_item)
        self._notify()
        return new_item

    def toggle_item(self, item_id: str) -> None:
        """Toggle an item between pending and completed."""
        for item in self._items:
            if item.id == item_id:
                item.status = (
                    ExampleStatus.COMPLETED
                    if item.status == ExampleStatus.PENDING
                    else ExampleStatus.PENDING
                )
                break
        self._notify()

    def delete_item(self, item_id: str) -> None:
        """Remove an item by ID."""
        self._items = [item for item in self._items if item.id != item_id]
        self._notify()
