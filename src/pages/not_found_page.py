"""Thin 404 Not Found page view."""

import flet as ft

from components.ui.app_button import AppButton
from layouts.main_layout import MainLayout, build_app_bar
from stores.app_store import AppStore
from styles.theme import AppColors, AppSpacing


def build_not_found_view(page: ft.Page, store: AppStore) -> ft.View:
    """Build the fallback 404 view for unknown routes."""

    async def go_home(_e: ft.Event[ft.Button]) -> None:
        await page.push_route("/")

    content = ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=AppSpacing.MD,
        controls=[
            ft.Icon(ft.Icons.ERROR_OUTLINE, size=64, color=AppColors.DANGER),
            ft.Text("404 - Không tìm thấy trang", size=24, weight=ft.FontWeight.W_700),
            ft.Text(
                f"Đường dẫn '{page.route}' không tồn tại trong hệ thống.",
                color=AppColors.TEXT_SECONDARY,
            ),
            AppButton("Về trang chủ", icon=ft.Icons.HOME, on_click=go_home),
        ],
    )

    return ft.View(
        route=page.route or "/404",
        appbar=build_app_bar(store, title="Không tìm thấy trang"),
        bgcolor=AppColors.BACKGROUND,
        controls=[MainLayout(content=content)],
    )
