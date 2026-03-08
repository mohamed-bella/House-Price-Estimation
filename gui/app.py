"""
app.py
Main Tkinter user interface for the House Price Estimation App.
Combines form collection, validation, and prediction.
"""

import tkinter as tk
from tkinter import ttk, messagebox

from gui.styles import *
from processing.data_processor import validate_inputs, encode_features, LOCATION_MAP
from ml.model import load_model, predict

class HousePriceApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Système d'Estimation du Prix d'une Maison")
        self.geometry("900x650")
        self.configure(bg=BG_COLOR)
        
        # Center window on screen
        self.eval('tk::PlaceWindow . center')

        try:
            self.model = load_model()
        except Exception as e:
            messagebox.showerror("Erreur ML", str(e))
            self.destroy()
            return

        self._setup_variables()
        self._build_ui()

    def _setup_variables(self):
        """Initialize Tkinter variables for form inputs."""
        self.var_surface = tk.StringVar(value="100")
        self.var_chambres = tk.StringVar(value="3")
        self.var_sdb = tk.StringVar(value="1")
        self.var_standing = tk.IntVar(value=3)
        self.var_localisation = tk.StringVar(value="Casablanca")
        
        self.var_garage = tk.BooleanVar(value=False)
        self.var_piscine = tk.BooleanVar(value=False)

    def _build_ui(self):
        """Construct the main layout."""
        # Make the main window responsive
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)

        # --- Header ---
        header_frame = tk.Frame(self, bg=BG_COLOR, pady=20)
        header_frame.grid(row=0, column=0, sticky="ew")

        lbl_title = tk.Label(header_frame, text="Estimation Immobilière IA", bg=BG_COLOR, fg=ACCENT_COLOR, font=FONT_TITLE)
        lbl_title.pack()
        
        lbl_subtitle = tk.Label(header_frame, text="Analysez et estimez le prix de votre maison marocaine", bg=BG_COLOR, fg=MUTED_TEXT, font=FONT_SUBTITLE)
        lbl_subtitle.pack()

        # --- Main Content Area ---
        content_frame = tk.Frame(self, bg=BG_COLOR, padx=30, pady=10)
        content_frame.grid(row=1, column=0, sticky="nsew")

        # Split content 60% Form / 40% Actions
        content_frame.columnconfigure(0, weight=6)
        content_frame.columnconfigure(1, weight=4)
        content_frame.rowconfigure(0, weight=1)

        # Left: Form
        self.form_frame = tk.Frame(content_frame, bg=BG_COLOR)
        self.form_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 20))

        # Right: Result & Buttons
        self.action_frame = tk.Frame(content_frame, bg=BG_COLOR)
        self.action_frame.grid(row=0, column=1, sticky="nsew", padx=(20, 0))

        self._build_form(self.form_frame)
        self._build_actions(self.action_frame)

    def _build_form(self, parent_frame):
        """Build the input form using grid for perfect alignment and responsiveness."""
        parent_frame.columnconfigure(1, weight=1) # The input column expands

        # Helper for common widget props
        def add_field(row, label, var, min_v, max_v):
            lbl = tk.Label(parent_frame, text=label, bg=BG_COLOR, fg=TEXT_COLOR, font=FONT_LABEL, anchor="w")
            lbl.grid(row=row, column=0, sticky="w", pady=10, padx=(0, 10))
            ent = tk.Spinbox(parent_frame, from_=min_v, to=max_v, textvariable=var, **ENTRY_STYLE)
            ent.grid(row=row, column=1, sticky="ew", pady=10, ipady=3)

        # Surface
        add_field(0, "Surface (m²) :", self.var_surface, 10, 2000)
        
        # Chambres
        add_field(1, "Chambres :", self.var_chambres, 1, 20)

        # SDB
        add_field(2, "Salles de bain :", self.var_sdb, 1, 10)

        # Standing
        lbl_standing = tk.Label(parent_frame, text="Standing (1-5) :", bg=BG_COLOR, fg=TEXT_COLOR, font=FONT_LABEL, anchor="w")
        lbl_standing.grid(row=3, column=0, sticky="w", pady=10, padx=(0, 10))
        
        standing_frame = tk.Frame(parent_frame, bg=BG_COLOR)
        standing_frame.grid(row=3, column=1, sticky="w", pady=10)
        self.star_labels = []
        for i in range(1, 6):
            lbl = tk.Label(standing_frame, text="★", font=("Segoe UI", 20), bg=BG_COLOR, fg=MUTED_TEXT, cursor="hand2")
            lbl.pack(side=tk.LEFT, padx=2)
            lbl.bind("<Button-1>", lambda e, val=i: self._set_standing(val))
            self.star_labels.append(lbl)
        self._set_standing(self.var_standing.get())

        # Localisation
        lbl_loc = tk.Label(parent_frame, text="Localisation :", bg=BG_COLOR, fg=TEXT_COLOR, font=FONT_LABEL, anchor="w")
        lbl_loc.grid(row=4, column=0, sticky="w", pady=10, padx=(0, 10))
        
        loc_frame = tk.Frame(parent_frame, bg=BG_COLOR)
        loc_frame.grid(row=4, column=1, sticky="ew", pady=10)
        loc_menu = tk.OptionMenu(loc_frame, self.var_localisation, *list(LOCATION_MAP.keys()))
        loc_menu.config(bg=CARD_COLOR, fg=TEXT_COLOR, font=FONT_VALUE, highlightthickness=0, activebackground=BG_COLOR, activeforeground=TEXT_COLOR)
        loc_menu["menu"].config(bg=CARD_COLOR, fg=TEXT_COLOR, font=FONT_VALUE)
        loc_menu.pack(fill=tk.X, expand=True)

        # Booleans
        bool_frame = tk.Frame(parent_frame, bg=BG_COLOR, pady=15)
        bool_frame.grid(row=5, column=0, columnspan=2, sticky="ew")
        tk.Checkbutton(bool_frame, text="Garage", variable=self.var_garage, **CHECKBOX_STYLE).pack(side=tk.LEFT, padx=(0, 40))
        tk.Checkbutton(bool_frame, text="Piscine", variable=self.var_piscine, **CHECKBOX_STYLE).pack(side=tk.LEFT)

    def _set_standing(self, value):
        """Update the visual state of the star rating."""
        self.var_standing.set(value)
        for i, lbl in enumerate(self.star_labels):
            if i < value:
                lbl.config(fg="#FFD700") # Gold
            else:
                lbl.config(fg=MUTED_TEXT)

    def _build_actions(self, parent_frame):
        """Build the predict button and result display."""
        # parent frame is already gridded into content_frame
        parent_frame.columnconfigure(0, weight=1)
        parent_frame.rowconfigure(1, weight=1) # Allow card to expand

        # Spacer
        tk.Label(parent_frame, bg=BG_COLOR, height=1).grid(row=0, column=0)

        # Result Card
        card = tk.Frame(parent_frame, bg=CARD_COLOR, padx=30, pady=40, highlightbackground=ACCENT_COLOR, highlightthickness=2)
        card.grid(row=1, column=0, sticky="nsew", pady=(0, 20))
        
        # Center contents within the card
        card.columnconfigure(0, weight=1)
        card.rowconfigure(0, weight=1)
        card.rowconfigure(3, weight=1)

        tk.Label(card, text="Prix Estimé", bg=CARD_COLOR, fg=MUTED_TEXT, font=FONT_SUBTITLE).grid(row=1, column=0, pady=(0, 10))
        
        self.lbl_result = tk.Label(card, text="-- MAD", bg=CARD_COLOR, fg=SUCCESS_COLOR, font=FONT_RESULT)
        self.lbl_result.grid(row=2, column=0)

        self.lbl_error = tk.Label(card, text="", bg=CARD_COLOR, fg=ERROR_COLOR, font=FONT_VALUE, wraplength=250, justify=tk.CENTER)
        self.lbl_error.grid(row=3, column=0, pady=(20, 0))

        # Buttons
        btn_calc = tk.Button(parent_frame, text="Estimer le Prix", command=self.on_predict, **BTN_PRIMARY_STYLE)
        btn_calc.grid(row=2, column=0, sticky="ew", pady=(0, 15))

        btn_reset = tk.Button(parent_frame, text="Réinitialiser", command=self.on_reset, **BTN_SECONDARY_STYLE)
        btn_reset.grid(row=3, column=0, sticky="ew")


    def on_predict(self):
        """Handle prediction click."""
        # Reset errors
        self.lbl_error.config(text="")
        
        raw_data = {
            "surface": self.var_surface.get(),
            "chambres": self.var_chambres.get(),
            "sdb": self.var_sdb.get(),
            "standing": self.var_standing.get(),
            "localisation": self.var_localisation.get(),
            "garage": self.var_garage.get(),
            "piscine": self.var_piscine.get()
        }

        # Validate
        errors = validate_inputs(raw_data)
        if errors:
            self.lbl_result.config(text="-- MAD", fg=ERROR_COLOR)
            self.lbl_error.config(text="\n".join(errors))
            return

        # Animate calculation effect simply by changing text briefly
        self.lbl_result.config(text="Calcul...", fg=TEXT_COLOR)
        self.update_idletasks()
        
        # Predict
        try:
            features = encode_features(raw_data)
            price = predict(self.model, features)
            
            # Format nicely: 1 250 000 MAD
            formatted_price = f"{int(price):,} MAD".replace(",", " ")
            
            # Small delay for visual effect
            self.after(300, lambda: self._show_result(formatted_price))

        except Exception as e:
            self.lbl_result.config(text="Erreur", fg=ERROR_COLOR)
            self.lbl_error.config(text=f"Erreur ML: {str(e)}")

    def _show_result(self, text):
        self.lbl_result.config(text=text, fg=SUCCESS_COLOR)

    def on_reset(self):
        """Reset form to defaults."""
        self.var_surface.set("100")
        self.var_chambres.set("3")
        self.var_sdb.set("1")
        self._set_standing(3)
        self.var_localisation.set("Casablanca")
        self.var_garage.set(False)
        self.var_piscine.set(False)
        
        self.lbl_result.config(text="-- MAD", fg=SUCCESS_COLOR)
        self.lbl_error.config(text="")
