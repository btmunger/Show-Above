# A project by Brian Munger

import tkinter as tk
from pathlib import Path
from tkinter import font as tkfont

from PIL import Image, ImageTk


BACKGROUND = "#08110b"
PANEL = "#0c1b10"
BORDER = "#2f7d43"
FOREGROUND = "#9cff9c"
ACCENT = "#ffbf5f"
MUTED = "#5ca36b"


class PlaneDisplay:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Show Above")
        self.root.configure(bg=BACKGROUND)
        self.root.geometry("980x340")
        self.root.minsize(680, 260)

        self.screen = tk.Frame(
            self.root,
            bg=PANEL,
            highlightbackground=BORDER,
            highlightcolor=BORDER,
            highlightthickness=2,
        )
        self.screen.pack(fill="both", expand=True, padx=22, pady=20)
        self.screen.grid_columnconfigure(0, weight=1)
        self.screen.grid_rowconfigure(1, weight=1)

        self.header_font = tkfont.Font(family="Consolas", size=12, weight="bold")
        self.header_label = tk.Label(
            self.screen,
            text="SHOW ABOVE -- LIVE AIR TRAFFIC",
            bg=PANEL,
            fg=ACCENT,
            font=self.header_font,
            anchor="w",
            padx=14,
            pady=8,
        )
        self.header_label.grid(row=0, column=0, sticky="ew")

        self.container = tk.Frame(self.screen, bg=PANEL)
        self.container.grid(row=1, column=0, sticky="nsew", padx=24, pady=(8, 18))
        self.container.grid_columnconfigure(1, weight=1)
        self.container.grid_rowconfigure(0, weight=1)

        self.logo_frame = tk.Frame(
            self.container,
            bg=BACKGROUND,
            highlightbackground=BORDER,
            highlightcolor=BORDER,
            highlightthickness=1,
        )
        self.logo_frame.grid(row=0, column=0, sticky="e", padx=(0, 34))

        self.logo_label = tk.Label(self.logo_frame, bg=BACKGROUND, padx=12, pady=12)
        self.logo_label.grid(row=0, column=0)

        self.text_frame = tk.Frame(self.container, bg=PANEL)
        self.text_frame.grid(row=0, column=1, sticky="w")

        self.callsign_font = tkfont.Font(family="Consolas", size=30, weight="bold")
        self.detail_font = tkfont.Font(family="Consolas", size=18)
        self.status_font = tkfont.Font(family="Consolas", size=16)

        self.callsign_label = tk.Label(
            self.text_frame,
            bg=PANEL,
            fg=ACCENT,
            font=self.callsign_font,
            anchor="w",
            justify="left",
        )
        self.callsign_label.pack(fill="x")

        self.detail_label = tk.Label(
            self.text_frame,
            bg=PANEL,
            fg=FOREGROUND,
            font=self.detail_font,
            anchor="w",
            justify="left",
        )
        self.detail_label.pack(fill="x", pady=(10, 0))

        self.status_label = tk.Label(
            self.text_frame,
            bg=PANEL,
            fg=MUTED,
            font=self.status_font,
            anchor="w",
            justify="left",
        )
        self.status_label.pack(fill="x", pady=(18, 0))

        self.logo_photo = None

    def update_plane(self, path, text="", logo_height=250):
        logo = self.load_logo(path, logo_height)
        self.logo_photo = ImageTk.PhotoImage(logo)
        self.logo_label.configure(image=self.logo_photo, text="")

        lines = text.splitlines()
        self.callsign_label.configure(text=lines[0] if lines else "")
        self.detail_label.configure(text="\n".join(lines[1:]))
        self.status_label.configure(text="")

    def update_status(self, message):
        self.logo_label.configure(image="", text="")
        self.logo_photo = None
        self.callsign_label.configure(text=message)
        self.detail_label.configure(text="")
        self.status_label.configure(text="")

    def load_logo(self, path, target_height):
        logo_path = Path(__file__).resolve().parent / path
        if not logo_path.exists():
            logo_path = Path(__file__).resolve().parent / "logos/default.png"

        img = Image.open(logo_path).convert("RGBA")
        bbox = img.getbbox()
        if bbox:
            img = img.crop(bbox)

        target_height = max(1, int(target_height))
        aspect_ratio = img.width / img.height
        target_width = max(1, round(target_height * aspect_ratio))
        return img.resize((target_width, target_height))

    def poll(self):
        self.root.update_idletasks()
        self.root.update()

    def close(self):
        self.root.destroy()


display = None


def get_display():
    global display
    if display is None:
        display = PlaneDisplay()
    return display


def print_image(path, text="", height=210, width=None):
    get_display().update_plane(path, text=text, logo_height=height)


def show_status(message):
    get_display().update_status(message)


def close_display():
    if display is not None:
        display.close()
