"""Reusable text input control with validation error display."""

from collections.abc import Callable
from typing import Any

import flet as ft

from styles.theme import AppColors, AppRadius


class AppInput(ft.Container):
    """Styled `ft.TextField` wrapper with helper/error management."""

    def __init__(
        self,
        *,
        label: str,
        hint_text: str = "",
        prefix_icon: ft.IconData | None = None,
        password: bool = False,
        multiline: bool = False,
        expand: bool | int | None = None,
        on_submit: Callable[[ft.Event[ft.TextField]], Any] | Callable[[], Any] | None = None,
    ) -> None:
        self._field = ft.TextField(
            label=label,
            hint_text=hint_text,
            prefix_icon=prefix_icon,
            password=password,
            can_reveal_password=password,
            multiline=multiline,
            border_radius=AppRadius.MD,
            border_color=AppColors.BORDER,
            focused_border_color=AppColors.PRIMARY,
            on_submit=on_submit,
            on_change=self._clear_error_on_change,
        )
        super().__init__(content=self._field, expand=expand)

    @property
    def value(self) -> str:
        """Return current text value."""
        return self._field.value or ""

    @value.setter
    def value(self, new_value: str) -> None:
        """Set text value."""
        self._field.value = new_value

    def set_error(self, message: str | None) -> None:
        """Display or clear validation error text."""
        self._field.error = message
        if self.page is not None:
            self._field.update()

    def clear(self) -> None:
        """Reset input value and error state."""
        self._field.value = ""
        self._field.error = None
        if self.page is not None:
            self._field.update()

    def _clear_error_on_change(self, _e: ft.Event[ft.TextField]) -> None:
        if self._field.error is not None:
            self._field.error = None
            if self.page is not None:
                self._field.update()
