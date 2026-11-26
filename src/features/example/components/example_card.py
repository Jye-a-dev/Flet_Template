"""Custom Flet Control for rendering an example item card."""

from collections.abc import Callable

import flet as ft

from features.example.types.example_types import ExampleItem, ExampleStatus
from styles.theme import AppColors, AppRadius, AppSpacing


class ExampleCard(ft.Container):
    """Interactive card displaying an `ExampleItem` with lifecycle hooks."""

    def __init__(
        self,
        item: ExampleItem,
        *,
        on_toggle: Callable[[str], None],
        on_delete: Callable[[str], None],
    ) -> None:
        self._item = item
        self._on_toggle = on_toggle
        self._on_delete = on_delete

        is_done = item.status == ExampleStatus.COMPLETED
        status_icon = ft.Icons.CHECK_CIRCLE if is_done else ft.Icons.RADIO_BUTTON_UNCHECKED
        status_color = AppColors.SUCCESS if is_done else AppColors.MUTED

        super().__init__(
            padding=ft.Padding.all(AppSpacing.MD),
            border_radius=AppRadius.MD,
            border=ft.Border.all(1, AppColors.BORDER),
            bgcolor=AppColors.SURFACE,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Row(
                        expand=True,
                        spacing=AppSpacing.SM,
                        controls=[
                            ft.IconButton(
                                icon=status_icon,
                                icon_color=status_color,
                                tooltip="Đổi trạng thái",
                                on_click=self._handle_toggle,
                            ),
                            ft.Column(
                                expand=True,
                                spacing=2,
                                controls=[
                                    ft.Text(
                                        item.title,
                                        size=15,
                                        weight=ft.FontWeight.W_600,
                                        color=(
                                            AppColors.MUTED if is_done else AppColors.TEXT_PRIMARY
                                        ),
                                    ),
                                    ft.Text(
                                        item.description or "Không có mô tả",
                                        size=13,
                                        color=AppColors.TEXT_SECONDARY,
                                    ),
                                ],
                            ),
                        ],
                    ),
                    ft.IconButton(
                        icon=ft.Icons.DELETE_OUTLINE,
                        icon_color=AppColors.DANGER,
                        tooltip="Xóa mục",
                        on_click=self._handle_delete,
                    ),
                ],
            ),
        )

    def did_mount(self) -> None:
        """Lifecycle hook called when the control is mounted to the page."""

    def will_unmount(self) -> None:
        """Lifecycle hook called before the control is removed from the page."""

    def _handle_toggle(self, _e: ft.Event[ft.IconButton]) -> None:
        self._on_toggle(self._item.id)

    def _handle_delete(self, _e: ft.Event[ft.IconButton]) -> None:
        self._on_delete(self._item.id)
