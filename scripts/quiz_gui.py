"""Tkinter window for one quiz. Import this module only when a display exists."""

from __future__ import annotations

import sys

from quiz_session import QuizSession, QuizSessionError, looks_like_code
from quiz_view import build_view, handle_multiple_toggle, handle_single_choice

try:
    import tkinter as tk
    from tkinter import messagebox, ttk
except ImportError:  # pragma: no cover - exercised when Tk is missing
    tk = None
    messagebox = None
    ttk = None

BG = "#f4f6f8"
CARD = "#ffffff"
CODE_BG = "#f7f9fb"
TEXT = "#1f2933"
MUTED = "#52606d"
ACCENT = "#1f4e79"
ACCENT_TEXT = "#ffffff"
BORDER = "#d9e2ec"
SAVED = "#0f6b4c"


class GuiUnavailable(RuntimeError):
    """The quiz window cannot start on this computer."""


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
    def __init__(self, session: QuizSession, root: tk.Tk | None = None):
        self.session = session
        self.root = root if root is not None else tk.Tk()
        self.root.title(session.title)
        self.root.configure(bg=BG)
        self.root.minsize(560, 480)
        self.root.geometry("860x680")
        self.choice_vars = {}
        self.multi_vars = {}
        self._wheel_bound = False
        self._build()
        self._render()
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _build(self) -> None:
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)

        header = tk.Frame(self.root, bg=BG, padx=20, pady=14)
        header.grid(row=0, column=0, sticky="ew")
        header.columnconfigure(0, weight=1)

        self.title_label = tk.Label(
            header,
            text=self.session.title,
            font=ui_font(18, "bold"),
            bg=BG,
            fg=TEXT,
            anchor="w",
            justify="left",
        )
        self.title_label.grid(row=0, column=0, sticky="ew")

        meta = tk.Frame(header, bg=BG)
        meta.grid(row=1, column=0, sticky="ew", pady=(6, 0))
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
        self.progress.grid(row=2, column=0, sticky="ew", pady=(8, 0))

        body = tk.Frame(self.root, bg=BG, padx=20)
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

        self.inner = tk.Frame(self.canvas, bg=CARD, padx=16, pady=14)
        self.inner_id = self.canvas.create_window((0, 0), window=self.inner, anchor="nw")
        self.inner.bind("<Configure>", self._on_inner_configure)
        self.canvas.bind("<Configure>", self._on_canvas_configure)
        self._bind_mousewheel()

        self.context_text = tk.Text(
            self.inner,
            wrap="word",
            height=3,
            font=ui_font(12),
            bg=CARD,
            fg=TEXT,
            relief="flat",
            padx=0,
            pady=0,
            highlightthickness=0,
        )
        self.context_text.configure(state="disabled")

        self.code_label = tk.Label(
            self.inner,
            text="Python code",
            font=ui_font(11, "bold"),
            bg=CARD,
            fg=MUTED,
            anchor="w",
        )
        code_wrap = tk.Frame(self.inner, bg=CODE_BG, highlightbackground=BORDER, highlightthickness=1)
        self.code_wrap = code_wrap
        code_wrap.columnconfigure(0, weight=1)
        code_wrap.rowconfigure(0, weight=1)
        self.code = tk.Text(
            code_wrap,
            wrap="none",
            height=8,
            font=mono_font(12),
            bg=CODE_BG,
            fg=TEXT,
            relief="flat",
            padx=8,
            pady=8,
            highlightthickness=0,
        )
        self.code.grid(row=0, column=0, sticky="nsew")
        code_scroll_y = ttk.Scrollbar(code_wrap, orient="vertical", command=self.code.yview)
        code_scroll_y.grid(row=0, column=1, sticky="ns")
        code_scroll_x = ttk.Scrollbar(code_wrap, orient="horizontal", command=self.code.xview)
        code_scroll_x.grid(row=1, column=0, sticky="ew")
        self.code.configure(yscrollcommand=code_scroll_y.set, xscrollcommand=code_scroll_x.set)
        self.code.configure(state="disabled")

        self.prompt = tk.Text(
            self.inner,
            wrap="word",
            height=4,
            font=ui_font(13),
            bg=CARD,
            fg=TEXT,
            relief="flat",
            padx=0,
            pady=0,
            highlightthickness=0,
        )
        self.prompt.tag_configure("code", font=mono_font(12), lmargin1=8, lmargin2=8)
        self.prompt.configure(state="disabled")

        self.options_frame = tk.Frame(self.inner, bg=CARD)

        footer = tk.Frame(self.root, bg=BG, padx=20, pady=12)
        footer.grid(row=2, column=0, sticky="ew")
        footer.columnconfigure(0, weight=1)

        self.status_label = tk.Label(
            footer, text="", font=ui_font(11), bg=BG, fg=MUTED, anchor="w"
        )
        self.status_label.grid(row=0, column=0, columnspan=4, sticky="ew", pady=(0, 8))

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
        self.root.bind("<Configure>", self._on_root_configure)

    def _bind_mousewheel(self) -> None:
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind_all("<Button-4>", self._on_mousewheel)
        self.canvas.bind_all("<Button-5>", self._on_mousewheel)
        self._wheel_bound = True

    def _unbind_mousewheel(self) -> None:
        if not self._wheel_bound:
            return
        self.canvas.unbind_all("<MouseWheel>")
        self.canvas.unbind_all("<Button-4>")
        self.canvas.unbind_all("<Button-5>")
        self._wheel_bound = False

    def _on_inner_configure(self, _event=None) -> None:
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_canvas_configure(self, event) -> None:
        self.canvas.itemconfigure(self.inner_id, width=event.width)

    def _on_root_configure(self, event) -> None:
        if event.widget is not self.root:
            return
        wrap = max(280, event.width - 90)
        self.title_label.configure(wraplength=wrap)
        for child in self.options_frame.winfo_children():
            child.configure(wraplength=wrap)

    def _on_mousewheel(self, event) -> None:
        widget = self.root.winfo_containing(event.x_root, event.y_root)
        target = self.canvas
        if widget is not None:
            current = widget
            while current is not None:
                if current is self.code:
                    target = self.code
                    break
                current = getattr(current, "master", None)
        if sys.platform == "darwin":
            delta = -1 * event.delta
        elif getattr(event, "num", None) == 4:
            delta = -1
        elif getattr(event, "num", None) == 5:
            delta = 1
        else:
            delta = -1 * int(event.delta / 120)
        target.yview_scroll(delta, "units")

    def _set_readonly_text(self, widget: tk.Text, text: str, height: int) -> None:
        widget.configure(state="normal")
        widget.delete("1.0", "end")
        widget.insert("1.0", text)
        widget.configure(height=height, state="disabled")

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
        line_count = max(2, min(8, len(lines) + 1))
        self.prompt.configure(height=line_count, state="disabled")

    def _set_code(self, text: str) -> None:
        lines = text.splitlines() or [text]
        height = max(4, min(12, len(lines)))
        self.code.configure(state="normal")
        self.code.delete("1.0", "end")
        self.code.insert("1.0", text.rstrip("\n"))
        self.code.configure(height=height, state="disabled")
        self.code.xview_moveto(0)
        self.code.yview_moveto(0)

    def _pack_context(self, view: dict) -> None:
        self.context_text.pack_forget()
        self.code_label.pack_forget()
        self.code_wrap.pack_forget()
        self.prompt.pack_forget()
        self.options_frame.pack_forget()
        if view["has_text"]:
            text_lines = view["context_text"].splitlines() or [view["context_text"]]
            self._set_readonly_text(
                self.context_text,
                view["context_text"].rstrip(),
                max(2, min(6, len(text_lines) + 1)),
            )
            self.context_text.pack(fill="x", pady=(0, 12))
        if view["has_code"]:
            self.code_label.pack(fill="x", pady=(0, 6))
            self._set_code(view["context_code"])
            self.code_wrap.pack(fill="x", pady=(0, 14))
        self.prompt.pack(fill="x", pady=(0, 12))
        self.options_frame.pack(fill="x")

    def _clear_options(self) -> None:
        for child in self.options_frame.winfo_children():
            child.destroy()
        self.choice_vars = {}
        self.multi_vars = {}

    def _render_options(self, view: dict) -> None:
        self._clear_options()
        current = view["choice"]
        wrap = max(280, self.root.winfo_width() - 90)
        if view["type"] == "multiple-select":
            selected = set(current or [])
            for option_id, label in view["options"]:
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
                    wraplength=wrap,
                    padx=4,
                    pady=6,
                )
                widget.pack(fill="x", anchor="w")
            return
        var = tk.StringVar(value=current or "")
        self.choice_vars["single"] = var
        for option_id, label in view["options"]:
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
                wraplength=wrap,
                padx=4,
                pady=6,
            )
            widget.pack(fill="x", anchor="w")

    def _render(self) -> None:
        view = build_view(self.session)
        self.progress_label.configure(text=view["progress"])
        self.count_label.configure(text=view["count"])
        self.progress.configure(maximum=view["total"], value=view["question_number"])
        self._pack_context(view)
        self._set_prompt(view["prompt"])
        self._render_options(view)
        self.prev_button.configure(state="normal" if view["can_previous"] else "disabled")
        self.next_button.configure(state="normal" if view["can_next"] else "disabled")
        self.status_label.configure(text=view["status"], fg=MUTED)
        self.canvas.yview_moveto(0)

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
            handle_single_choice(self.session, option_id)
        except QuizSessionError as error:
            messagebox.showerror("Invalid choice", str(error))
            return
        except OSError as error:
            messagebox.showerror("Could not save", str(error))
            return
        self.status_label.configure(text=self.session.status_text(), fg=SAVED)
        self.count_label.configure(
            text=f"{self.session.answered_count()} of {self.session.total} answered"
        )

    def _on_multi(self, option_id: str) -> None:
        try:
            handle_multiple_toggle(self.session, option_id)
        except QuizSessionError as error:
            messagebox.showerror("Invalid choice", str(error))
            return
        except OSError as error:
            messagebox.showerror("Could not save", str(error))
            return
        self.status_label.configure(text=self.session.status_text(), fg=SAVED)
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
        self.close()

    def _on_close(self) -> None:
        if self._save_quietly():
            self.close()

    def _root_exists(self) -> bool:
        try:
            return bool(self.root.winfo_exists())
        except tk.TclError:
            return False

    def close(self) -> None:
        self._unbind_mousewheel()
        if self._root_exists():
            self.root.destroy()

    def run(self) -> None:
        try:
            self.root.mainloop()
        finally:
            self._unbind_mousewheel()
            if self._root_exists():
                self.root.destroy()


def gui_available() -> bool:
    """Return True when Tkinter can be imported and a display is likely present.

    This check does not create a Tk root. A probe window can hang on a broken
    display, and the real window would then create a second root.
    """
    if tk is None:
        return False
    if sys.platform.startswith("linux"):
        import os

        if not os.environ.get("DISPLAY") and not os.environ.get("WAYLAND_DISPLAY"):
            return False
    return True


def run_gui(session: QuizSession) -> int:
    if tk is None:
        raise GuiUnavailable("Tkinter is not available in this Python install.")
    try:
        window = QuizWindow(session)
    except tk.TclError as error:
        raise GuiUnavailable(str(error)) from error
    window.run()
    return 0
