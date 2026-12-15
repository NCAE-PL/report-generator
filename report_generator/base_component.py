from abc import ABC, abstractmethod


class BaseComponent(ABC):
    """
    BaseComponent.

    Base class for all components in the report generator.
    """

    TRANSLATIONS: dict[str, str] = {}
    ORDER: list[str] = []
    COLOR_MAP: dict[str, str] = {}
    PLOTLY_JS: bool | str = "cdn"
    PLOTLY_FONT: dict = dict(
        family="Inter, ui-sans-serif, system-ui, -apple-system, Roboto, Arial",
        size=12,
        color="#1f2937",
    )
    ADDITIONAL_PLOTLY_LAYOUT_CONFIG: dict = {}

    @classmethod
    def get_translation(cls, key: str | list[str]) -> str | list[str]:
        """
        Return the translation for the given key.

        Args:
            key (str): The key for which to retrieve the translation.

        Returns:
            str: The translated string.

        """
        if isinstance(key, list):
            return [cls.TRANSLATIONS.get(k, k) for k in key] if cls.TRANSLATIONS else key
        return cls.TRANSLATIONS.get(key, key) if cls.TRANSLATIONS else key

    @classmethod
    def reorder(cls, list_to_order: list[str]) -> list[str]:
        """
        Reorders the given list based on the ORDER class variable.

        Args:
            list_to_order (list[str]): The list to reorder.

        Returns:
            list[str]: The reordered list.

        """
        if cls.ORDER is None:
            return list_to_order

        return sorted(
            list_to_order,
            key=lambda x: cls.ORDER.index(x) if x in cls.ORDER else len(cls.ORDER),
        )

    @classmethod
    def get_color(cls, key: str | list[str]) -> str | list[str]:
        """
        Return the color for the given key based on the COLOR_MAP class variable.

        Args:
            key (str | list[str]): The key or list of keys for which to retrieve the color.

        Returns:
            str | list[str]: The color or list of colors corresponding to the key(s).

        """
        if isinstance(key, list):
            return [cls.COLOR_MAP.get(k, "#000000") for k in key] if cls.COLOR_MAP else key
        return cls.COLOR_MAP.get(key, "#000000") if cls.COLOR_MAP else key

    @classmethod
    @abstractmethod
    def generate(cls, *args: list, **kwargs: dict) -> None:
        """
        Abstract method to be implemented by subclasses for generating the component.

        Args:
            *args: Variable length argument list.
            **kwargs: Arbitrary keyword arguments.

        Returns:
            None

        """
        raise NotImplementedError("Subclasses must implement this method.")
