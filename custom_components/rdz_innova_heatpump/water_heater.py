"""
Place this code in custom_components/rdz_innova_heatpump/water_heater.py
"""
from homeassistant.components.water_heater import (
    WaterHeaterEntity,
    WaterHeaterEntityFeature,
    STATE_OFF,
    STATE_ON,
)
from homeassistant.const import ATTR_TEMPERATURE, UnitOfTemperature

from . import DOMAIN, HeatPumpEntity

async def async_setup_entry(hass, entry, async_add_entities):
    """Set up water heater."""
    coordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([HeatPumpWaterHeater(coordinator)])

class HeatPumpWaterHeater(HeatPumpEntity, WaterHeaterEntity):
    """Heat pump water heater entity."""

    def __init__(self, coordinator):
        """Initialize the water heater entity."""
        super().__init__(coordinator)
        self._attr_name = "Heat Pump DHW"
        self._attr_unique_id = f"{DOMAIN}_water_heater"
        self._attr_temperature_unit = UnitOfTemperature.CELSIUS
        self._attr_min_temp = 35
        self._attr_max_temp = 60
        self._attr_target_temperature_step = 0.5
        self._attr_supported_features = WaterHeaterEntityFeature.TARGET_TEMPERATURE

    @property
    def current_temperature(self):
        """Return the current temperature."""
        return self.coordinator.data.get("dhw_temp_t3")

    @property
    def target_temperature(self):
        """Return the target temperature."""
        return self.coordinator.data.get("dhw_setpoint")

    @property
    def state(self):
        """Return the current state."""
        if self.coordinator.data.get("is_dhw", False):
            return STATE_ON
        return STATE_OFF

    async def async_set_temperature(self, **kwargs):
        """Set new target temperature."""
        temperature = kwargs.get(ATTR_TEMPERATURE)
        await self.coordinator.set_dhw_setpoint(temperature)