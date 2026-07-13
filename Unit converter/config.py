"""
Configuration settings for the Unit Converter application
"""

# Application settings
APP_NAME = "Unit Converter Application"
WINDOW_SIZE = "800x600"
THEME = "clam"  # Default theme

# Theme colors
LIGHT_THEME = {
    "bg": "#ffffff",
    "fg": "#000000",
    "button_bg": "#e0e0e0",
    "button_fg": "#000000",
    "entry_bg": "#ffffff",
    "entry_fg": "#000000",
    "highlight_bg": "#0078d7",
    "highlight_fg": "#ffffff"
}


# Conversion settings
DEFAULT_PRECISION = 4
MAX_PRECISION = 10
MIN_PRECISION = 0

# History settings
HISTORY_FILE = "history/conversions.csv"
MAX_HISTORY_ITEMS = 100

# API settings (for currency conversion)
CURRENCY_API_URL = "https://api.exchangerate-api.com/v4/latest/USD"
CURRENCY_UPDATE_INTERVAL = 3600  # 1 hour in seconds

# File paths
ASSETS_DIR = "assets"
ICONS_DIR = "assets/icons"
STYLES_DIR = "assets/styles"

# Supported conversion categories
CONVERSION_CATEGORIES = [
    "Length",
    "Weight",
    "Temperature",
    "Area",
    "Volume",
    "Speed",
    "Time",
    "Pressure",
    "Energy",
    "Currency"
] 