"""Tkinter window for one quiz. Import this module only when a display exists."""

from __future__ import annotations

import sys
import tkinter as tk
from tkinter import messagebox, ttk

from quiz_session import QuizSession, QuizSessionError, looks_like_code, option_items

BG = "#f4f6f8"
CARD = "#ffffff"
TEXT = "#1f2933"
MUTED = "#52606d"
ACCENT = "#1f4e79"
ACCENT_TEXT = "#ffffff"
BORDER = "#d9e2ec"
SAVED = "#0f6b4c"


def ui_font(size: int, weight: str = "normal") -> tuple:
    if sys.platform == "win32":
        family = "Segoe UI"
    elif sys.platform == "darwin":
        family = "Helvetica Neue"
    else:
        family = "DejaVu Sans"
    return (family, size, weight)


def mono_font(size: int) -> tuple:
    if sys.platform == "win32":
        family = "Consolas"
    elif sys.platform == "darwin":
        family = "Menlo"
    else:
        family = "DejaVu Sans Mono"
    return (family, size)


class QuizWindow:
    def __init__(self, session: QuizSession):
        self.session = session
        self.root = tk.Tk()
        self.root.title(session.title)
        self.root.configure(bg=BG)
        self.root.minsize(640, 520)
        self.root.geometry("820x640")
        self.choice_vars = {}
        self.multi_vars = {}
        self._build()
        self._render()
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _build(self) -> None:
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)

        header = tk.Frame(self.root, bg=BG, padx=24, pady=18)
        header.grid(row=0, column=0, sticky="ew")
        header.columnconfigure(0, weight=1)

        self.title_label = tk.Label(
            header,
            text=self.session.title,
            font=ui_font(20, "bold"),
            bg=BG,
            fg=TEXT,
            anchor="w",
            justify="left",
        )
        self.title_label.grid(row=0, column=0, sticky="ew")

        meta = tk.Frame(header, bg=BG)
        meta.grid(row=1, column=0, sticky="ew", pady=(8, 0))
        meta.columnconfigure(0, weight=1)
        self.progress_label = tk.Label(
            meta, text="", font=ui_font(12), bg=BG, fg=MUTED, anchor="w"
        )
        self.progress_label.grid(row=0, column=0, sticky="w")
        self.count_label = tk.Label(
            meta, text="", font=ui_font(12), bg=BG, fg=MUTED, anchor="e"
        )
        self.count_label.grid(row=0, column=1, sticky="e")

        self.progress = ttk.Progressbar(header, mode="determinate")
        self.progress.grid(row=2, column=0, sticky="ew", pady=(10, 0))

        body = tk.Frame(self.root, bg=BG, padx=24)
        body.grid(row=1, column=0, sticky="nsew")
        body.columnconfigure(0, weight=1)
        body.rowconfigure(0, weight=1)

        card = tk.Frame(body, bg=CARD, highlightbackground=BORDER, highlightthickness=1)
        card.grid(row=0, column=0, sticky="nsew")
        card.columnconfigure(0, weight=1)
        card.rowconfigure(0, weight=1)

        self.canvas = tk.Canvas(card, bg=CARD, highlightthickness=0, bd=0)
        self.canvas.grid(row=0, column=0, sticky="nsew")
        scroll = ttk.Scrollbar(card, orient="vertical", command=self.canvas.yview)
        scroll.grid(row=0, column=1, sticky="ns")
        self.canvas.configure(yscrollcommand=scroll.set)

        self.inner = tk.Frame(self.canvas, bg=CARD, padx=20, pady=18)
        self.inner_id = self.canvas.create_window((0, 0), window=self.inner, anchor="nw")
        self.inner.bind("<Configure>", self._on_inner_configure)
        self.canvas.bind("<Configure>", self._on_canvas_configure)
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind_all("<Button-4>", self._on_mousewheel)
        self.canvas.bind_all("<Button-5>", self._on_mousewheel)

        self.prompt = tk.Text(
            self.inner,
            wrap="word",
            height=6,
            font=ui_font(13),
            bg=CARD,
            fg=TEXT,
            relief="flat",
            padx=0,
            pady=0,
            highlightthickness=0,
        )
        self.prompt.pack(fill="x", pady=(0, 16))
        self.prompt.tag_configure("code", font=mono_font(12), lmargin1=8, lmargin2=8)
        self.prompt.configure(state="disabled")

        self.options_frame = tk.Frame(self.inner, bg=CARD)
        self.options_frame.pack(fill="x")

        footer = tk.Frame(self.root, bg=BG, padx=24, pady=16)
        footer.grid(row=2, column=0, sticky="ew")
        footer.columnconfigure(0, weight=1)

        self.status_label = tk.Label(
            footer, text="", font=ui_font(11), bg=BG, fg=MUTED, anchor="w"
        )
        self.status_label.grid(row=0, column=0, columnspan=4, sticky="ew", pady=(0, 10))

        self.prev_button = tk.Button(
            footer, text="Previous", command=self._previous, font=ui_font(11), padx=12, pady=6
        )
        self.prev_button.grid(row=1, column=0, sticky="w")
        self.next_button = tk.Button(
            footer, text="Next", command=self._next, font=ui_font(11), padx=12, pady=6
        )
        self.next_button.grid(row=1, column=1, sticky="w", padx=(8, 0))
        self.save_button = tk.Button(
            footer,
            text="Save",
            command=self._save,
            font=ui_font(11),
            padx=12,
            pady=6,
        )
        self.save_button.grid(row=1, column=2, sticky="e", padx=(8, 0))
        self.finish_button = tk.Button(
            footer,
            text="Finish",
            command=self._finish,
            font=ui_font(11, "bold"),
            bg=ACCENT,
            fg=ACCENT_TEXT,
            padx=14,
            pady=6,
        )
        self.finish_button.grid(row=1, column=3, sticky="e", padx=(8, 0))

        self.root.bind("<Left>", lambda _event: self._previous())
        self.root.bind("<Right>", lambda _event: self._next())

    def _on_inner_configure(self, _event=None) -> None:
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_canvas_configure(self, event) -> None:
        self.canvas.itemconfigure(self.inner_id, width=event.width)

    def _on_mousewheel(self, event) -> None:
        if sys.platform == "darwin":
            delta = -1 * event.delta
        elif getattr(event, "num", None) == 4:
            delta = -1
        elif getattr(event, "num", None) == 5:
            delta = 1
        else:
            delta = -1 * int(event.delta / 120)
        self.canvas.yview_scroll(delta, "units")

    def _set_prompt(self, text: str) -> None:
        self.prompt.configure(state="normal")
        self.prompt.delete("1.0", "end")
        lines = text.splitlines() or [text]
        for index, line in enumerate(lines):
            tag = "code" if looks_like_code(line) or line.startswith((" ", "\t")) else None
            if tag:
                self.prompt.insert("end", line, tag)
            else:
                self.prompt.insert("end", line)
            if index < len(lines) - 1:
                self.prompt.insert("end", "\n")
        line_count = max(3, min(16, len(lines) + 1))
        self.prompt.configure(height=line_count, state="disabled")

    def _clear_options(self) -> None:
        for child in self.options_frame.winfo_children():
            child.destroy()
        self.choice_vars = {}
        self.multi_vars = {}

    def _render_options(self, question: dict) -> None:
        self._clear_options()
        current = self.session.current_choice()
        if question["type"] == "multiple-select":
            selected = set(current or [])
            for option_id, label in option_items(question):
                var = tk.BooleanVar(value=option_id in selected)
                self.multi_vars[option_id] = var
                font = mono_font(12) if looks_like_code(label) else ui_font(12)
                widget = tk.Checkbutton(
                    self.options_frame,
                    text=f"{option_id}.  {label}",
                    variable=var,
                    command=lambda oid=option_id: self._on_multi(oid),
                    font=font,
                    bg=CARD,
                    fg=TEXT,
                    activebackground=CARD,
                    anchor="w",
                    justify="left",
                    wraplength=700,
                    padx=4,
                    pady=6,
                )
                widget.pack(fill="x", anchor="w")
            return
        var = tk.StringVar(value=current or "")
        self.choice_vars["single"] = var
        for option_id, label in option_items(question):
            font = mono_font(12) if looks_like_code(label) else ui_font(12)
            widget = tk.Radiobutton(
                self.options_frame,
                text=f"{option_id}.  {label}",
                variable=var,
                value=option_id,
                command=lambda oid=option_id: self._on_single(oid),
                font=font,
                bg=CARD,
                fg=TEXT,
                activebackground=CARD,
                anchor="w",
                justify="left",
                wraplength=700,
                padx=4,
                pady=6,
            )
            widget.pack(fill="x", anchor="w")

    def _render(self) -> None:
        question = self.session.current_question()
        self.progress_label.configure(text=self.session.progress_text())
        self.count_label.configure(
            text=f"{self.session.answered_count()} of {self.session.total} answered"
        )
        self.progress.configure(maximum=self.session.total, value=self.session.question_number())
        self._set_prompt(question["prompt"])
        self._render_options(question)
        self.prev_button.configure(state="normal" if self.session.index > 0 else "disabled")
        self.next_button.configure(
            state="normal" if self.session.index + 1 < self.session.total else "disabled"
        )
        self.status_label.configure(text=self.session.status_text(), fg=MUTED)
        self.canvas.yview_moveto(0)
        self.title_label.configure(wraplength=max(400, self.root.winfo_width() - 80))

    def _save_quietly(self) -> bool:
        try:
            self.session.save()
        except (OSError, QuizSessionError) as error:
            messagebox.showerror("Could not save", str(error))
            return False
        self.status_label.configure(text=self.session.status_text(), fg=SAVED)
        return True

    def _on_single(self, option_id: str) -> None:
        try:
            self.session.choose_single(option_id)
        except QuizSessionError as error:
            messagebox.showerror("Invalid choice", str(error))
            return
        self._save_quietly()
        self.count_label.configure(
            text=f"{self.session.answered_count()} of {self.session.total} answered"
        )

    def _on_multi(self, option_id: str) -> None:
        try:
            self.session.toggle_multiple(option_id)
        except QuizSessionError as error:
            messagebox.showerror("Invalid choice", str(error))
            return
        self._save_quietly()
        self.count_label.configure(
            text=f"{self.session.answered_count()} of {self.session.total} answered"
        )

    def _previous(self) -> None:
        if not self._save_quietly():
            return
        if self.session.go_previous():
            self._render()

    def _next(self) -> None:
        if not self._save_quietly():
            return
        if self.session.go_next():
            self._render()

    def _save(self) -> None:
        if self._save_quietly():
            self.status_label.configure(
                text="Saved. " + self.session.status_text(), fg=SAVED
            )

    def _finish(self) -> None:
        if not self._save_quietly():
            return
        messagebox.showinfo(
            "Answers saved",
            "Your answers were saved.\nRun pytest on this folder to check them.",
        )
        self.root.destroy()

    def _on_close(self) -> None:
        if self._save_quietly():
            self.root.destroy()

    def run(self) -> None:
        self.root.mainloop()


def gui_available() -> bool:
    try:
        import tkinter as tkinter_module
    except ImportError:
        return False
    if sys.platform.startswith("linux"):
        import os

        if not os.environ.get("DISPLAY") and not os.environ.get("WAYLAND_DISPLAY"):
            return False
    try:
        probe = tkinter_module.Tk()
        probe.withdraw()
        probe.destroy()
    except tkinter_module.TclError:
        return False
    return True


def run_gui(session: QuizSession) -> int:
    window = QuizWindow(session)
    window.run()
    return 0
