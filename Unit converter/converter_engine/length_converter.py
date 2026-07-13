from . import BaseConverter

class LengthConverter(BaseConverter):
    def __init__(self):
        super().__init__()
        # Define length units in meters (base unit)
        self.units = {
            "millimeter": 0.001,
            "centimeter": 0.01,
            "meter": 1.0,
            "kilometer": 1000.0,
            "inch": 0.0254,
            "foot": 0.3048,
            "yard": 0.9144,
            "mile": 1609.344,
            "nautical mile": 1852.0
        }
        
    def convert(self, value: float, from_unit: str, to_unit: str) -> float:
        # Validate units
        is_valid, error_msg = self.validate_units(from_unit, to_unit)
        if not is_valid:
            raise ValueError(error_msg)
            
        # Convert to base unit (meters)
        base_value = value * self.units[from_unit]
        
        # Convert from base unit to target unit
        result = base_value / self.units[to_unit]
        
        return result
        
    def get_units(self) -> list:
        return list(self.units.keys()) 