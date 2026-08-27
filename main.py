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
        style.configure("App.TFrame", background="#10131a")
        style.configure("Card.TFrame", background="#191e29")
        style.configure("Title.TLabel", background="#10131a", foreground="#f4f7fb", font=("Segoe UI", 24, "bold"))
        style.configure("Muted.TLabel", background="#10131a", foreground="#aeb8c9", font=("Segoe UI", 10))
        style.configure("Status.TLabel", background="#191e29", foreground="#aeb8c9", font=("Segoe UI", 10, "bold"))
        style.configure("Primary.TButton", font=("Segoe UI", 11, "bold"), padding=(16, 10))

    def _build_interface(self) -> None:
        root = ttk.Frame(self, style="App.TFrame", padding=24)
        root.pack(fill="both", expand=True)

        header = ttk.Frame(root, style="App.TFrame")
        header.pack(fill="x")
        ttk.Label(header, text="REN", style="Title.TLabel").pack(side="left")
        ttk.Label(header, text="Desktop Interacting AI Companion", style="Muted.TLabel").pack(side="left", padx=(12, 0), pady=(10, 0))

        card = ttk.Frame(root, style="Card.TFrame", padding=16)
        card.pack(fill="x", pady=(20, 14))
        ttk.Label(card, textvariable=self.status, style="Status.TLabel").pack(side="left")
        self.listen_button = ttk.Button(card, text="Start listening", style="Primary.TButton", command=self.toggle_listening)
        self.listen_button.pack(side="right")

        self.transcript = tk.Text(
            root,
            height=16,
            wrap="word",
            background="#191e29",
            foreground="#edf2f7",
            insertbackground="#edf2f7",
            relief="flat",
            padx=16,
            pady=14,
            font=("Segoe UI", 11),
            state="disabled",
        )
        self.transcript.pack(fill="both", expand=True)

        composer = ttk.Frame(root, style="App.TFrame")
        composer.pack(fill="x", pady=(14, 0))
        entry = ttk.Entry(composer, textvariable=self.message, font=("Segoe UI", 11))
        entry.pack(side="left", fill="x", expand=True)
        entry.bind("<Return>", lambda _event: self.send_message())
        entry.focus_set()
        ttk.Button(composer, text="Send", style="Primary.TButton", command=self.send_message).pack(side="left", padx=(10, 0))

    def toggle_listening(self) -> None:
        self.is_listening = not self.is_listening
        if self.is_listening:
            self.status.set("Listening — release in Milestone 1 to send")
            self.listen_button.configure(text="Stop listening")
        else:
            self.status.set("Ready")
            self.listen_button.configure(text="Start listening")

    def send_message(self) -> None:
        text = self.message.get().strip()
        if not text:
            return
        self._add_message("You", text)
        self.message.set("")
        self._add_message("REN", "Message received. AI responses will be connected in Milestone 2.")

    def _add_message(self, speaker: str, text: str) -> None:
        self.transcript.configure(state="normal")
        self.transcript.insert("end", f"{speaker}\n", ("speaker",))
        self.transcript.insert("end", f"{text}\n\n")
        self.transcript.tag_configure("speaker", foreground="#79b8ff", font=("Segoe UI", 10, "bold"))
        self.transcript.configure(state="disabled")
        self.transcript.see("end")


if __name__ == "__main__":
    RenApp().mainloop()
