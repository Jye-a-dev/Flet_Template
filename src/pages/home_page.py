"""Thin Home page view connecting MainLayout and the Example feature."""

import flet as ft
from pydantic import ValidationError

from components.ui.app_button import AppButton
from components.ui.app_input import AppInput
from features.example.components.example_card import ExampleCard
from features.example.services.example_service import ExampleService
from features.example.types.example_types import ExampleItem
from layouts.main_layout import MainLayout, build_app_bar
from stores.app_store import AppStore
from styles.theme import AppColors, AppRadius, AppSpacing


class ExampleWorkspace(ft.Column):
    """Reactive workspace control managing form submission and item list."""

    def __init__(self, service: ExampleService) -> None:
        self._service = service
        self._title_input = AppInput(
            label="Tiêu đề công việc",
            hint_text="Ví dụ: Thiết lập CI/CD pipeline",
            prefix_icon=ft.Icons.TASK_ALT,
        )
        self._desc_input = AppInput(
            label="Mô tả ngắn",
            hint_text="Tùy chọn (tối đa 240 ký tự)",
            prefix_icon=ft.Icons.NOTES,
        )
        self._submit_btn = AppButton(
            "Thêm mục",
            icon=ft.Icons.ADD,
            on_click=self._handle_submit,
        )
        self._list_column = ft.Column(spacing=AppSpacing.SM)
        self._count_badge = ft.Text(
            size=13,
            color=AppColors.TEXT_SECONDARY,
            weight=ft.FontWeight.W_500,
        )

        form_card = ft.Container(
            padding=ft.Padding.all(AppSpacing.MD),
            border_radius=AppRadius.LG,
            border=ft.Border.all(1, AppColors.BORDER),
            bgcolor=AppColors.SURFACE,
            content=ft.Column(
                spacing=AppSpacing.MD,
                controls=[
                    ft.Text(
                        "Quản lý công việc mẫu (Pydantic v2 + httpx async)",
                        size=18,
                        weight=ft.FontWeight.W_700,
                        color=AppColors.TEXT_PRIMARY,
                    ),
                    self._title_input,
                    self._desc_input,
                    ft.Row(
                        alignment=ft.MainAxisAlignment.END,
                        controls=[self._submit_btn],
                    ),
                ],
            ),
        )

        super().__init__(
            spacing=AppSpacing.LG,
            controls=[
                form_card,
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text(
                            "Danh sách công việc",
                            size=16,
                            weight=ft.FontWeight.W_700,
                            color=AppColors.TEXT_PRIMARY,
                        ),
                        self._count_badge,
                    ],
                ),
                self._list_column,
            ],
        )
        self._render_items(self._service.items, should_update=False)

    def did_mount(self) -> None:
        """Subscribe to `ExampleService` when mounted."""
        self._service.subscribe(self._on_items_changed)

    def will_unmount(self) -> None:
        """Unsubscribe from `ExampleService` when unmounted."""
        self._service.unsubscribe(self._on_items_changed)

    def _on_items_changed(self, items: list[ExampleItem]) -> None:
        self._render_items(items, should_update=True)

    def _render_items(self, items: list[ExampleItem], *, should_update: bool) -> None:
        self._count_badge.value = f"{len(items)} mục"
        if not items:
            self._list_column.controls = [
                ft.Container(
                    padding=ft.Padding.all(AppSpacing.LG),
                    alignment=ft.Alignment.CENTER,
                    content=ft.Text(
                        "Chưa có mục nào. Hãy thêm mục mới ở trên!",
                        color=AppColors.MUTED,
                    ),
                )
            ]
        else:
            self._list_column.controls = [
                ExampleCard(
                    item,
                    on_toggle=self._service.toggle_item,
                    on_delete=self._service.delete_item,
                )
                for item in items
            ]
        if should_update and self.page is not None:
            self.update()

    async def _handle_submit(self, _e: ft.Event[ft.Button]) -> None:
        self._title_input.set_error(None)
        self._desc_input.set_error(None)
        self._submit_btn.set_loading(True)
        try:
            await self._service.add_item(
                title=self._title_input.value,
                description=self._desc_input.value,
            )
            self._title_input.clear()
            self._desc_input.clear()
        except ValidationError as exc:
            for err in exc.errors():
                loc = err.get("loc", ())
                msg = err.get("msg", "Dữ liệu không hợp lệ")
                if "title" in loc:
                    self._title_input.set_error(msg)
                elif "description" in loc:
                    self._desc_input.set_error(msg)
        finally:
            self._submit_btn.set_loading(False)


def build_home_view(_page: ft.Page, store: AppStore) -> ft.View:
    """Build the `/` Home view."""
    service = ExampleService()
    return ft.View(
        route="/",
        appbar=build_app_bar(store),
        scroll=ft.ScrollMode.AUTO,
        bgcolor=AppColors.BACKGROUND,
        controls=[MainLayout(content=ExampleWorkspace(service))],
    )
