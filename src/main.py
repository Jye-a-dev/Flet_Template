"""Application entry point for Flet."""

import flet as ft

from router.app_router import AppRouter
from stores.app_store import AppStore
from styles.theme import build_dark_theme, build_light_theme


async def main(page: ft.Page) -> None:
    """Initialize global theme, state store, and router."""
    store = AppStore(page=page)

    page.title = store.state.app_title
    page.theme = build_light_theme()
    page.dark_theme = build_dark_theme()
    page.theme_mode = store.state.theme_mode

    router = AppRouter(page=page, store=store)
    router.navigate(page.route or "/")


if __name__ == "__main__":
    ft.run(main)
