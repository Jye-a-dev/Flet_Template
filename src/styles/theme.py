"""Design tokens and Flet Material themes."""

import flet as ft


class AppColors:
    """Semantic color palette using PascalCase `ft.Colors`."""

    PRIMARY = ft.Colors.INDIGO_600
    PRIMARY_LIGHT = ft.Colors.INDIGO_400
    SECONDARY = ft.Colors.TEAL_600
    SUCCESS = ft.Colors.GREEN_600
    WARNING = ft.Colors.AMBER_600
    DANGER = ft.Colors.RED_600
    SURFACE = ft.Colors.WHITE
    BACKGROUND = ft.Colors.GREY_50
    BORDER = ft.Colors.GREY_200
    TEXT_PRIMARY = ft.Colors.GREY_900
    TEXT_SECONDARY = ft.Colors.GREY_600
    MUTED = ft.Colors.GREY_400


class AppSpacing:
    """Consistent spacing scale (px)."""

    XS = 4
    SM = 8
    MD = 16
    LG = 24
    XL = 32


class AppRadius:
    """Consistent border radius scale (px)."""

    SM = 6
    MD = 10
    LG = 16
    FULL = 9999


def build_light_theme() -> ft.Theme:
    """Build the default light Material 3 theme."""
    return ft.Theme(
        color_scheme_seed=AppColors.PRIMARY,
        use_material3=True,
    )


def build_dark_theme() -> ft.Theme:
    """Build the dark Material 3 theme."""
    return ft.Theme(
        color_scheme_seed=AppColors.PRIMARY_LIGHT,
        use_material3=True,
    )
