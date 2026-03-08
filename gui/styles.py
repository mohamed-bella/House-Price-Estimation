"""
styles.py
Constants for the Tkinter dark theme GUI.
"""

# Colors
BG_COLOR       = "#1A1A2E"  # Deep Navy
CARD_COLOR     = "#16213E"  # Slightly lighter navy for panels
ACCENT_COLOR   = "#E94560"  # Coral Red for highlights and buttons
TEXT_COLOR     = "#EAEAEA"  # Off-white for general text
MUTED_TEXT     = "#8892B0"  # Gray-blue for subtitles/hints
SUCCESS_COLOR  = "#4CAF50"  # Green for success
ERROR_COLOR    = "#FF5252"  # Red for errors

# Fonts
FONT_TITLE     = ("Segoe UI", 24, "bold")
FONT_SUBTITLE  = ("Segoe UI", 12, "italic")
FONT_LABEL     = ("Segoe UI", 11, "bold")
FONT_VALUE     = ("Segoe UI", 11)
FONT_BTN       = ("Segoe UI", 12, "bold")
FONT_RESULT    = ("Segoe UI", 22, "bold")

# Widget Configuration Dictionaries for easy unpacking
ENTRY_STYLE = {
    "bg": CARD_COLOR,
    "fg": TEXT_COLOR,
    "insertbackground": TEXT_COLOR, # Cursor color
    "font": FONT_VALUE,
    "relief": "flat",
    "highlightthickness": 1,
    "highlightcolor": ACCENT_COLOR,
    "highlightbackground": "#0F3460"
}

BTN_PRIMARY_STYLE = {
    "bg": ACCENT_COLOR,
    "fg": "#FFFFFF",
    "font": FONT_BTN,
    "relief": "flat",
    "activebackground": "#D03050",
    "activeforeground": "#FFFFFF",
    "cursor": "hand2",
    "pady": 10,
    "padx": 20
}

BTN_SECONDARY_STYLE = {
    "bg": CARD_COLOR,
    "fg": TEXT_COLOR,
    "font": FONT_BTN,
    "relief": "flat",
    "activebackground": "#0F3460",
    "activeforeground": "#FFFFFF",
    "cursor": "hand2",
    "pady": 10,
    "padx": 20
}

CHECKBOX_STYLE = {
    "bg": BG_COLOR,
    "fg": TEXT_COLOR,
    "font": FONT_LABEL,
    "activebackground": BG_COLOR,
    "activeforeground": TEXT_COLOR,
    "selectcolor": CARD_COLOR,
    "cursor": "hand2"
}
