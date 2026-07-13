import tkinter as tk
from tkinter import ttk, messagebox
from converter_engine.weight_converter import WeightConverter
from config import DEFAULT_PRECISION

class WeightPage:
    def __init__(self, parent, theme_manager=None):
        self.parent = parent
        self.converter = WeightConverter()
        
        # Create main frame
        self.frame = ttk.Frame(parent, style="Main.TFrame")
        self.frame.pack(fill=tk.BOTH, expand=True)
        
        # Configure styles
        self.configure_styles()
        
        # Create back button at top left
        back_button = ttk.Button(
            self.frame,
            text="← Back",
            command=self.go_back,
            style="Back.TButton"
        )
        back_button.place(x=10, y=10)
        
        # Create a container frame for centering
        container_frame = ttk.Frame(self.frame, style="Container.TFrame")
        container_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        
        # Create header
        self.create_header(container_frame)
        
        # Create conversion interface
        self.create_conversion_interface(container_frame)
        
        # Create result display
        self.create_result_display(container_frame)
        
    def configure_styles(self):
        """Configure custom styles for the UI"""
        style = ttk.Style()
        
        # Configure main frame style
        style.configure(
            "Main.TFrame",
            background="#9CCAF7"
        )
        
        # Configure container frame style
        style.configure(
            "Container.TFrame",
            background="#FFFFFF",
            relief="flat"
        )
        
        # Configure back button style
        style.configure(
            "Back.TButton",
            font=("Helvetica", 10),
            padding=5,
            background="#6EC1E4",
            foreground="white"
        )
        
        # Configure title style
        style.configure(
            "Title.TLabel",
            font=("Helvetica", 24, "bold"),
            foreground="#2C3E50",
            background="#FFFFFF"
        )
        
        # Configure input label style
        style.configure(
            "Input.TLabel",
            font=("Helvetica", 12),
            foreground="#34495E",
            background="#FFFFFF"
        )
        
        # Configure entry style
        style.configure(
            "Custom.TEntry",
            font=("Helvetica", 12),
            padding=5,
            fieldbackground="#F8F9FA"
        )
        
        # Configure combobox style
        style.configure(
            "Custom.TCombobox",
            font=("Helvetica", 12),
            padding=5,
            fieldbackground="#F8F9FA"
        )
        
        # Configure button styles
        style.configure(
            "Action.TButton",
            font=("Helvetica", 12),
            padding=10,
            background="#6EC1E4",
            foreground="white"
        )
        
        style.configure(
            "Swap.TButton",
            font=("Helvetica", 12),
            padding=10,
            background="#7FBA7A",
            foreground="white"
        )
        
        # Configure result label style
        style.configure(
            "Result.TLabel",
            font=("Helvetica", 16),
            foreground="#2C3E50",
            background="#FFFFFF"
        )
        
    def create_header(self, parent):
        """Create the header with title"""
        header_frame = ttk.Frame(parent, style="Container.TFrame")
        header_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Title
        title_label = ttk.Label(
            header_frame,
            text="Weight Converter",
            style="Title.TLabel"
        )
        title_label.pack(pady=10)
        
    def create_conversion_interface(self, parent):
        """Create the conversion input interface"""
        input_frame = ttk.Frame(parent, style="Container.TFrame")
        input_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Value input
        value_label = ttk.Label(input_frame, text="Value:", style="Input.TLabel")
        value_label.grid(row=0, column=0, padx=5, pady=5, sticky="e")
        
        self.value_var = tk.StringVar()
        value_entry = ttk.Entry(
            input_frame,
            textvariable=self.value_var,
            width=20,
            style="Custom.TEntry"
        )
        value_entry.grid(row=0, column=1, padx=5, pady=5)
        
        # From unit selection
        from_label = ttk.Label(input_frame, text="From:", style="Input.TLabel")
        from_label.grid(row=1, column=0, padx=5, pady=5, sticky="e")
        
        self.from_unit_var = tk.StringVar()
        from_unit_combo = ttk.Combobox(
            input_frame,
            textvariable=self.from_unit_var,
            values=self.converter.get_units(),
            state="readonly",
            width=20,
            style="Custom.TCombobox"
        )
        from_unit_combo.grid(row=1, column=1, padx=5, pady=5)
        from_unit_combo.set(self.converter.get_units()[0])
        
        # To unit selection
        to_label = ttk.Label(input_frame, text="To:", style="Input.TLabel")
        to_label.grid(row=2, column=0, padx=5, pady=5, sticky="e")
        
        self.to_unit_var = tk.StringVar()
        to_unit_combo = ttk.Combobox(
            input_frame,
            textvariable=self.to_unit_var,
            values=self.converter.get_units(),
            state="readonly",
            width=20,
            style="Custom.TCombobox"
        )
        to_unit_combo.grid(row=2, column=1, padx=5, pady=5)
        to_unit_combo.set(self.converter.get_units()[1])
        
        # Button frame
        button_frame = ttk.Frame(input_frame, style="Container.TFrame")
        button_frame.grid(row=3, column=0, columnspan=2, pady=20)
        
        # Convert button
        convert_button = ttk.Button(
            button_frame,
            text="Convert",
            command=self.perform_conversion,
            style="Action.TButton"
        )
        convert_button.pack(side=tk.LEFT, padx=10)
        
        # Swap button
        swap_button = ttk.Button(
            button_frame,
            text="↔ Swap",
            command=self.swap_units,
            style="Swap.TButton"
        )
        swap_button.pack(side=tk.LEFT, padx=10)
        
    def create_result_display(self, parent):
        """Create the result display area"""
        result_frame = ttk.Frame(parent, style="Container.TFrame")
        result_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Result label
        self.result_var = tk.StringVar()
        result_label = ttk.Label(
            result_frame,
            textvariable=self.result_var,
            style="Result.TLabel"
        )
        result_label.pack(pady=20)
        
    def perform_conversion(self):
        """Perform the unit conversion"""
        try:
            value = float(self.value_var.get())
            from_unit = self.from_unit_var.get()
            to_unit = self.to_unit_var.get()
            
            result = self.converter.convert(value, from_unit, to_unit)
            formatted_result = self.converter.format_result(result, DEFAULT_PRECISION)
            
            self.result_var.set(f"{value} {from_unit} = {formatted_result} {to_unit}")
            
        except ValueError as e:
            messagebox.showerror("Error", str(e))
            
    def swap_units(self):
        """Swap the from and to units"""
        from_unit = self.from_unit_var.get()
        to_unit = self.to_unit_var.get()
        
        self.from_unit_var.set(to_unit)
        self.to_unit_var.set(from_unit)
        
    def go_back(self):
        """Return to the home page"""
        self.frame.destroy()
        from ui.home_page import HomePage
        HomePage(self.parent, None) 