"""Prepare quiz display data without opening a window.

The Tkinter window and the terminal fallback both use this view. Tests can
check the code, choices, and saved selection without a graphical display.
"""

from __future__ import annotations

from quiz_session import QuizSession, option_items


def handle_single_choice(session: QuizSession, option_id: str):
    """Save one single-choice or true-false selection."""
    session.choose_single(option_id)
    return session.save()


def handle_multiple_toggle(session: QuizSession, option_id: str):
    """Save one multiple-select toggle."""
    session.toggle_multiple(option_id)
    return session.save()


def build_view(session: QuizSession) -> dict:
    """Return the current quiz screen as plain data."""
    question = session.current_question()
    context = session.current_context()
    choice = session.current_choice()
    return {
        "title": session.title,
        "progress": session.progress_text(),
        "count": f"{session.answered_count()} of {session.total} answered",
        "question_number": session.question_number(),
        "total": session.total,
        "context_text": context.get("text") or "",
        "context_code": context.get("code") or "",
        "has_code": bool((context.get("code") or "").strip()),
        "has_text": bool((context.get("text") or "").strip()),
        "prompt": question["prompt"],
        "type": question["type"],
        "options": option_items(question),
        "choice": choice,
        "status": session.status_text(),
        "can_previous": session.index > 0,
        "can_next": session.index + 1 < session.total,
        "answered": session.answered_count(),
    }


def format_terminal_question(session: QuizSession) -> str:
    """Render one terminal screen, including shared code when the quiz has it."""
    view = build_view(session)
    lines = [
        "",
        view["title"],
        view["progress"],
        "",
    ]
    if view["has_text"]:
        lines.extend([view["context_text"].rstrip(), ""])
    if view["has_code"]:
        lines.append("Python code:")
        lines.append(view["context_code"].rstrip("\n"))
        lines.append("")
    lines.extend([view["prompt"], ""])
    for option_id, label in view["options"]:
        lines.append(f"{option_id}. {label}")
    lines.append("")
    choice = view["choice"]
    if choice is None:
        lines.append("Current choice: unanswered")
    elif isinstance(choice, list):
        lines.append("Current choice: " + ", ".join(choice))
    else:
        lines.append(f"Current choice: {choice}")
    lines.append(view["status"])
    if view["type"] == "multiple-select":
        lines.append("Choose one or more ids, separated by commas:")
    else:
        ids = "/".join(option_id for option_id, _label in view["options"])
        lines.append(f"Choose {ids}:")
    return "\n".join(lines)
