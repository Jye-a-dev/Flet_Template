"""Reusable button control built on Flet 1.x `ft.Button`."""

from collections.abc import Awaitable, Callable
from typing import Any, Literal

import flet as ft

from styles.theme import AppColors, AppRadius

ButtonVariant = Literal["primary", "secondary", "outline", "danger"]
ButtonClickHandler = (
    Callable[[ft.Event[ft.Button]], Any]
    | Callable[[ft.Event[ft.Button]], Awaitable[Any]]
    | Callable[[], Any]
)


class AppButton(ft.Container):
    """Styled button control with semantic variants and loading state."""

    def __init__(
        self,
        label: str,
        *,
        icon: ft.IconData | None = None,
        variant: ButtonVariant = "primary",
        loading: bool = False,
        disabled: bool = False,
        on_click: ButtonClickHandler | None = None,
    ) -> None:
        self._label = label
        self._variant = variant
        self._loading = loading
        self._is_disabled = disabled or loading

        bgcolor, color, border_side = self._resolve_variant_style(variant)
        button_content: str | ft.Control = (
            ft.Row(
                controls=[
                    ft.ProgressRing(width=16, height=16, stroke_width=2, color=color),
                    ft.Text(label, color=color, weight=ft.FontWeight.W_600),
                ],
                tight=True,
                spacing=8,
            )
            if loading
            else label
        )

        self._button = ft.Button(
            content=button_content,
            icon=None if loading else icon,
            icon_color=color,
            color=color,
            bgcolor=bgcolor,
            disabled=self._is_disabled,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=AppRadius.MD),
                side=border_side,
                padding=ft.Padding.symmetric(horizontal=16, vertical=12),
            ),
            on_click=on_click,
        )
        super().__init__(content=self._button)

    @staticmethod
    def _resolve_variant_style(
        variant: ButtonVariant,
    ) -> tuple[ft.Colors | None, ft.Colors, ft.BorderSide | None]:
        if variant == "secondary":
            return AppColors.SECONDARY, ft.Colors.WHITE, None
        if variant == "danger":
            return AppColors.DANGER, ft.Colors.WHITE, None
        if variant == "outline":
            return (
                ft.Colors.TRANSPARENT,
                AppColors.PRIMARY,
                ft.BorderSide(width=1, color=AppColors.PRIMARY),
            )
        return AppColors.PRIMARY, ft.Colors.WHITE, None

    def set_loading(self, loading: bool) -> None:
        """Toggle loading state and update UI safely."""
        self._loading = loading
        self._button.disabled = loading or self._is_disabled
        _, color, _ = self._resolve_variant_style(self._variant)
        if loading:
            self._button.content = ft.Row(
                controls=[
                    ft.ProgressRing(width=16, height=16, stroke_width=2, color=color),
                    ft.Text(self._label, color=color, weight=ft.FontWeight.W_600),
                ],
                tight=True,
                spacing=8,
            )
        else:
            self._button.content = self._label
        if self.page is not None:
            self.update()
