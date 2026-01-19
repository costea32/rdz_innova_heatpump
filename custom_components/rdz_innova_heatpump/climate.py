"""
Place this code in custom_components/rdz_innova_heatpump/climate.py
"""
import logging
from typing import Any, Dict, List, Optional

from homeassistant.components.climate import (
    ClimateEntity,
    ClimateEntityFeature,
    HVACMode,
    HVACAction,
)
from homeassistant.const import (
    ATTR_TEMPERATURE,
    UnitOfTemperature,
)

from . import DOMAIN, HeatPumpEntity

_LOGGER = logging.getLogger(__name__)

# Define available HVAC modes based on heat pump capabilities
HVAC_MODES = [HVACMode.HEAT, HVACMode.COOL, HVACMode.OFF]

async def async_setup_entry(hass, entry, async_add_entities):
    """Set up the heat pump climate."""
    coordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([HeatPumpClimate(coordinator)])

class HeatPumpClimate(HeatPumpEntity, ClimateEntity):
    """Heat pump climate entity."""

    def __init__(self, coordinator):
        """Initialize the heat pump climate entity."""
        super().__init__(coordinator)
        self._attr_name = "Heat Pump Water Temperature"
        self._attr_unique_id = f"{DOMAIN}_climate"
        self._attr_temperature_unit = UnitOfTemperature.CELSIUS
        self._attr_hvac_modes = HVAC_MODES
        self._attr_supported_features = ClimateEntityFeature.TARGET_TEMPERATURE
        self._attr_min_temp = 35
        self._attr_max_temp = 60
        self._attr_target_temperature_step = 0.5

    @property
    def current_temperature(self) -> Optional[float]:
        """Return the current temperature."""
        # Use T1 (inflow temperature) as the current temperature
        return self.coordinator.data.get("water_temp_t1")

    @property
    def target_temperature(self) -> Optional[float]:
        """Return the target temperature."""
        return self.coordinator.data.get("water_setpoint")

    @property
    def hvac_mode(self) -> str:
        """Return the current HVAC mode."""
        if self.coordinator.data.get("is_standby", False):
            return HVACMode.OFF
        elif self.coordinator.data.get("is_cooling", False):
            return HVACMode.COOL
        else:
            return HVACMode.HEAT

    @property
    def hvac_action(self) -> Optional[str]:
        """Return the current HVAC action."""
        if self.coordinator.data.get("is_standby", False):
            return HVACAction.OFF
        elif self.coordinator.data.get("is_cooling", False) and self.coordinator.data.get("is_working", False):
            return HVACAction.COOLING
        elif self.coordinator.data.get("is_heating", False) and self.coordinator.data.get("is_working", False):
            return HVACAction.HEATING
        else:
            return HVACAction.IDLE

    async def async_set_temperature(self, **kwargs) -> None:
        """Set new target temperature."""
        if ATTR_TEMPERATURE not in kwargs:
            return

        temperature = kwargs[ATTR_TEMPERATURE]
        await self.coordinator.set_water_setpoint(temperature)
        self.async_write_ha_state()

    async def async_set_hvac_mode(self, hvac_mode: str) -> None:
        """Set HVAC mode."""
        # Note: This would require additional endpoints to control the heat pump mode
        # For now, we'll just log that this functionality isn't implemented
        _LOGGER.warning("Setting HVAC mode is not currently supported by this integration")
        # In the future, you could implement this if the heat pump API supports mode changes