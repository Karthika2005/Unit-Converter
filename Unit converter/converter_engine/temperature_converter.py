from . import BaseConverter

class TemperatureConverter:
    def __init__(self):
        self.units = ["Celsius", "Fahrenheit", "Kelvin"]
        
    def get_units(self):
        return self.units
        
    def convert(self, value, from_unit, to_unit):
        if from_unit not in self.units or to_unit not in self.units:
            raise ValueError("Invalid unit")
            
        # Convert to Celsius first
        if from_unit == "Celsius":
            celsius = value
        elif from_unit == "Fahrenheit":
            celsius = (value - 32) * 5/9
        else:  # Kelvin
            celsius = value - 273.15
            
        # Convert from Celsius to target unit
        if to_unit == "Celsius":
            return celsius
        elif to_unit == "Fahrenheit":
            return (celsius * 9/5) + 32
        else:  # Kelvin
            return celsius + 273.15
        
    def format_result(self, value, precision=2):
        return f"{value:.{precision}f}" 