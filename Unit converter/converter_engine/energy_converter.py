from . import BaseConverter

class EnergyConverter:
    def __init__(self):
        self.units = ["Joule", "Kilojoule", "Calorie", "Kilocalorie", "Watt-hour", "Kilowatt-hour", "Electron-volt", "British Thermal Unit"]
        self.conversion_factors = {
            "Joule": 1.0,
            "Kilojoule": 1000.0,
            "Calorie": 4.184,
            "Kilocalorie": 4184.0,
            "Watt-hour": 3600.0,
            "Kilowatt-hour": 3600000.0,
            "Electron-volt": 1.60218e-19,
            "British Thermal Unit": 1055.06
        }
        
    def get_units(self):
        return self.units
        
    def convert(self, value, from_unit, to_unit):
        if from_unit not in self.units or to_unit not in self.units:
            raise ValueError("Invalid unit")
            
        # Convert to base unit (Joule)
        base_value = value * self.conversion_factors[from_unit]
        
        # Convert from base unit to target unit
        result = base_value / self.conversion_factors[to_unit]
        
        return result
        
    def format_result(self, value, precision=2):
        return f"{value:.{precision}f}" 