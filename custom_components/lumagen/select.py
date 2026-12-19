"""Select platform for the Lumagen integration."""

from __future__ import annotations

from homeassistant.components.select import SelectEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import LumagenConfigEntry
from .const import DOMAIN, SUBTITLE_SHIFTS
from .coordinator import LumagenDataUpdateCoordinator
from .entity import LumagenEntity


async def async_setup_entry(
    hass: HomeAssistant,
    entry: LumagenConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the Lumagen select entities."""
    coordinator: LumagenDataUpdateCoordinator = hass.data[DOMAIN][entry.entry_id]

    async_add_entities([LumagenSubtitleShift(coordinator)])


class LumagenSubtitleShift(LumagenEntity, SelectEntity):  # pylint: disable=abstract-method
    """Moves the image up so that subtitles in the lower black bar show."""

    _attr_name = "Subtitle Shift"
    _attr_icon = "mdi:subtitles-outline"
    _attr_options = list(SUBTITLE_SHIFTS)

    def __init__(self, coordinator: LumagenDataUpdateCoordinator) -> None:
        """Initialize the select."""
        super().__init__(coordinator, "subtitle_shift")

    @property
    def available(self) -> bool:
        """Return if the Lumagen reports a known subtitle shift."""
        return super().available and self.current_option is not None

    @property
    def current_option(self) -> str | None:
        """Return the shift the Lumagen reports."""
        data = self.coordinator.data

        if data is None or data.status is None:
            return None

        value = data.status.get("subtitle_shift_status")

        return value if value in SUBTITLE_SHIFTS else None

    async def async_select_option(self, option: str) -> None:
        """Set the subtitle shift."""
        await self.coordinator.async_set_subtitle_shift(option)
