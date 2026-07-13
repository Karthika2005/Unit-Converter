import tkinter as tk
from tkinter import ttk, messagebox
from config import CONVERSION_CATEGORIES
from ui.length_page import LengthPage
from ui.weight_page import WeightPage
from ui.temperature_page import TemperaturePage
from ui.area_page import AreaPage
from ui.time_page import TimePage
from ui.volume_page import VolumePage
from ui.speed_page import SpeedPage
from ui.pressure_page import PressurePage
from ui.energy_page import EnergyPage
from ui.currency_page import CurrencyPage

class HomePage:
    def __init__(self, parent, theme_manager=None):
        self.parent = parent
        
        # Create main frame
        self.frame = ttk.Frame(parent, style="Main.TFrame")
        self.frame.pack(fill=tk.BOTH, expand=True)
        
        # Configure styles
        self.configure_styles()
        
        # Create header
        self.create_header()
        
        # Create category grid
        self.create_category_grid()
        
    def configure_styles(self):
        style = ttk.Style()
        
        # Configure main frame style
        style.configure(
            "Main.TFrame",
            background="#FFFFFF"
        )
        
        # Configure header frame style
        style.configure(
            "Header.TFrame",
            background="#9CCAF7"
        )
        
        # Configure grid frame style
        style.configure(
            "Grid.TFrame",
            background="white"
        )
        
        # Configure category button frame style
        style.configure(
            "Category.TFrame",
            background="white",
            relief="flat",
            borderwidth=0
        )
        
        # Configure Category.TButton style
        style.configure(
            "Category.TButton",
            font=("Helvetica", 12),
            padding=15,
            background="#6EC1E4",
            foreground="white"
        )
        
        # Configure hover effect
        style.map(
            "Category.TButton",
            background=[("active", "#5AB1D4")],
            foreground=[("active", "white")]
        )
        
        # Configure title style
        style.configure(
            "Title.TLabel",
            font=("Helvetica", 24, "bold"),
            foreground="#2C3E50",
            background="#9CCAF7"
        )
        
        # Configure footer frame style
        style.configure(
            "Footer.TFrame",
            background="#FFFFFF"
        )
        
        # Configure footer label style
        style.configure(
            "Footer.TLabel",
            font=("Helvetica", 10),
            foreground="#7F8C8D",
            background="#FFFFFF"
        )
        
    def create_header(self):
        header_frame = ttk.Frame(self.frame, style="Header.TFrame")
        header_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Title with custom style
        title_label = ttk.Label(
            header_frame,
            text="Unit Converter",
            style="Title.TLabel"
        )
        title_label.pack(pady=20)
        
    def create_category_grid(self):
        grid_frame = ttk.Frame(self.frame, style="Grid.TFrame")
        grid_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Configure grid
        for i in range(3):
            grid_frame.columnconfigure(i, weight=1)
        for i in range(4):
            grid_frame.rowconfigure(i, weight=1)
            
        # Categories with colors
        categories = [
            ("Length", self.open_length, "#6EC1E4"),      # Soft Blue
            ("Weight", self.open_weight, "#7FBA7A"),     # Soft Green
            ("Temperature", self.open_temperature, "#F7A35C"), # Soft Orange
            ("Area", self.open_area, "#6EC1E4"),         # Soft Blue
            ("Time", self.open_time, "#7FBA7A"),         # Soft Green
            ("Volume", self.open_volume, "#F7A35C"),     # Soft Orange
            ("Speed", self.open_speed, "#6EC1E4"),       # Soft Blue
            ("Pressure", self.open_pressure, "#7FBA7A"), # Soft Green
            ("Energy", self.open_energy, "#F7A35C"),     # Soft Orange
            ("Currency", self.open_currency, "#6EC1E4")  # Soft Blue
        ]
        
        # Create category buttons with custom styles
        for i, (name, command, color) in enumerate(categories):
            row = i // 3
            col = i % 3
            
            # Create a frame for the button to add padding and border
            button_frame = ttk.Frame(grid_frame)
            button_frame.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
            
            # Configure button frame style
            button_frame.configure(style="Category.TFrame")
            
            # Create the button
            button = ttk.Button(
                button_frame,
                text=name,
                command=command,
                style="Category.TButton"
            )
            button.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
            
            # Bind hover events
            button.bind("<Enter>", lambda e, b=button: self.on_enter(b))
            button.bind("<Leave>", lambda e, b=button: self.on_leave(b))
            
        # Create footer with copyright
        footer_frame = ttk.Frame(self.frame, style="Footer.TFrame")
        footer_frame.pack(fill=tk.X, padx=20, pady=10)
        
        copyright_label = ttk.Label(
            footer_frame,
            text="© 2025 Unit Converter Application. All rights reserved.",
            style="Footer.TLabel"
        )
        copyright_label.pack(pady=10)
        
    def on_enter(self, button):
        button.configure(style="Category.TButton")
        
    def on_leave(self, button):
        button.configure(style="Category.TButton")
        
    def open_length(self):
        self.frame.destroy()
        LengthPage(self.parent, None)
        
    def open_weight(self):
        self.frame.destroy()
        WeightPage(self.parent, None)
        
    def open_temperature(self):
        self.frame.destroy()
        TemperaturePage(self.parent, None)
        
    def open_area(self):
        self.frame.destroy()
        AreaPage(self.parent, None)
        
    def open_time(self):
        self.frame.destroy()
        TimePage(self.parent, None)
        
    def open_volume(self):
        self.frame.destroy()
        VolumePage(self.parent, None)
        
    def open_speed(self):
        self.frame.destroy()
        SpeedPage(self.parent, None)
        
    def open_pressure(self):
        self.frame.destroy()
        PressurePage(self.parent, None)
        
    def open_energy(self):
        self.frame.destroy()
        EnergyPage(self.parent, None)
        
    def open_currency(self):
        self.frame.destroy()
        CurrencyPage(self.parent, None)
        
    def recreate_home(self):
        self.frame.destroy()
        HomePage(self.parent, None) 