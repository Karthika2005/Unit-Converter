from . import BaseConverter

class PressureConverter:
    def __init__(self):
        self.units = ["Pascal", "Kilopascal", "Megapascal", "Bar", "PSI", "Atmosphere", "Torr", "Millimeter of Mercury"]
        self.conversion_factors = {
            "Pascal": 1.0,
            "Kilopascal": 1000.0,
            "Megapascal": 1000000.0,
            "Bar": 100000.0,
            "PSI": 6894.76,
            "Atmosphere": 101325.0,
            "Torr": 133.322,
            "Millimeter of Mercury": 133.322
        }
        
    def get_units(self):
        return self.units
        
    def convert(self, value, from_unit, to_unit):
        if from_unit not in self.units or to_unit not in self.units:
            raise ValueError("Invalid unit")
            
        # Convert to base unit (Pascal)
        base_value = value * self.conversion_factors[from_unit]
        
        # Convert from base unit to target unit
        result = base_value / self.conversion_factors[to_unit]
        
        return result
        
    def format_result(self, value, precision=2):
        return f"{value:.{precision}f}" 