#REN Desktop, nantinya installable on Android.
from __future__ import annotations
import tkinter as tk
from tkinter import ttk

class RenApp(tk.Tk):
    #Shell for future PTT Ren Companion.
    def __init__(self):
        super().__init__()
        self.title("REN - Your Voice Companion")
        self.geometry("760x560")
        self.minsize(620, 460)
        self.configure(bg="#10131a")

        self.status = tk.StringVar(value="Ready")
        self.message = tk.StringVar()
        self.is_listening = False

        self._configure_theme()
        self._build_interface()
        self._add_message("REN", "Hi Choom, i'm REN. I'm ready to keep you a company. Type a message to test convo flow!")

    def _configure_theme(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.conf