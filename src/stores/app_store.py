"""Global reactive application state backed by Flet PubSub."""

from collections.abc import Callable
from dataclasses import dataclass, field

import flet as ft


@dataclass
class AppState:
    """Global state snapshot."""

    theme_mode: ft.ThemeMode = ft.ThemeMode.LIGHT
    app_title: str = "Flet Production Template"


@dataclass
class AppStore:
    """Global store coordinating cross-view updates via `page.pubsub`."""

    page: ft.Page
    state: AppState = field(default_factory=AppState)
    _listeners: list[Callable[[AppState], None]] = field(default_factory=list)

    def subscribe(self, listener: Callable[[AppState], None]) -> None:
        """Register a listener for global state changes."""
        if listener not in self._listeners:
            self._listeners.append(listener)

    def unsubscribe(self, listener: Callable[[AppState], None]) -> None:
        """Remove a registered listener."""
        if listener in self._listeners:
            self._listeners.remove(listener)

    def toggle_theme(self) -> None:
        """Toggle between light and dark theme modes."""
        self.state.theme_mode = (
            ft.ThemeMode.DARK if self.state.theme_mode == ft.ThemeMode.LIGHT else ft.ThemeMode.LIGHT
        )
        self.page.theme_mode = self.state.theme_mode
        self.page.pubsub.send_all({"type": "theme_changed", "mode": self.state.theme_mode.value})
        for listener in list(self._listeners):
            listener(self.state)
        self.page.update()
