"""Centralized application router managing `page.views`."""

from collections.abc import Callable

import flet as ft

from pages.home_page import build_home_view
from pages.not_found_page import build_not_found_view
from stores.app_store import AppStore

RouteBuilder = Callable[[ft.Page, AppStore], ft.View]

ROUTES: dict[str, RouteBuilder] = {
    "/": build_home_view,
}


class AppRouter:
    """Handles route changes and view stack navigation."""

    def __init__(self, page: ft.Page, store: AppStore) -> None:
        self._page = page
        self._store = store
        self._page.on_route_change = self._on_route_change
        self._page.on_view_pop = self._on_view_pop

    def navigate(self, route: str) -> None:
        """Render the view matching `route`."""
        builder = ROUTES.get(route, build_not_found_view)
        self._page.views.clear()
        self._page.views.append(builder(self._page, self._store))
        self._page.update()

    def _on_route_change(self, e: ft.RouteChangeEvent) -> None:
        self.navigate(e.route)

    async def _on_view_pop(self, _e: ft.ViewPopEvent) -> None:
        if len(self._page.views) > 1:
            self._page.views.pop()
            top_view = self._page.views[-1]
            await self._page.push_route(top_view.route)
