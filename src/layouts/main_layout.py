"""Main application layout shell with AppBar and centered content slot."""

import flet as ft

from stores.app_store import AppStore
from styles.theme import AppColors, AppSpacing


def build_app_bar(store: AppStore, *, title: str | None = None) -> ft.AppBar:
    """Create the shared top `ft.AppBar` with theme toggle action."""
    is_dark = store.state.theme_mode == ft.ThemeMode.DARK
    return ft.AppBar(
        title=ft.Text(
            title or store.state.app_title,
            weight=ft.FontWeight.W_700,
        ),
        center_title=False,
        bgcolor=AppColors.PRIMARY,
        color=ft.Colors.WHITE,
        actions=[
            ft.IconButton(
                icon=ft.Icons.LIGHT_MODE if is_dark else ft.Icons.DARK_MODE,
                icon_color=ft.Colors.WHITE,
                tooltip="Đổi giao diện Sáng / Tối",
                on_click=lambda _e: store.toggle_theme(),
            ),
        ],
    )


class MainLayout(ft.Container):
    """Centered responsive container layout for application pages."""

    def __init__(self, *, content: ft.Control, max_width: int = 840) -> None:
        super().__init__(
            expand=True,
            alignment=ft.Alignment.TOP_CENTER,
            padding=ft.Padding.symmetric(horizontal=AppSpacing.MD, vertical=AppSpacing.LG),
            content=ft.Container(
                width=max_width,
                content=content,
            ),
        )
