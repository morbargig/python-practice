"""Answer a quiz in the terminal when a window cannot open."""

from __future__ import annotations

from quiz_session import QuizSession, QuizSessionError, option_items


HELP = (
    "Type an option id, then Enter. "
    "For more than one choice, separate ids with commas. "
    "n = next, p = previous, s = save, q = finish."
)


def render_question(session: QuizSession) -> str:
    question = session.current_question()
    lines = [
        "",
        session.title,
        session.progress_text(),
        "",
        question["prompt"],
        "",
    ]
    for option_id, label in option_items(question):
        lines.append(f"{option_id}. {label}")
    lines.append("")
    choice = session.current_choice()
    if choice is None:
        lines.append("Current choice: unanswered")
    elif isinstance(choice, list):
        lines.append("Current choice: " + ", ".join(choice))
    else:
        lines.append(f"Current choice: {choice}")
    lines.append(session.status_text())
    if question["type"] == "multiple-select":
        lines.append("Choose one or more ids, separated by commas:")
    else:
        ids = "/".join(option_id for option_id, _label in option_items(question))
        lines.append(f"Choose {ids}:")
    return "\n".join(lines)


def parse_choice(session: QuizSession, raw: str):
    question = session.current_question()
    text = raw.strip()
    allowed = [option_id for option_id, _label in option_items(question)]
    lookup = {option_id.lower(): option_id for option_id in allowed}
    if question["type"] == "multiple-select":
        if not text:
            return None
        parts = [part.strip() for part in text.replace(" ", ",").split(",") if part.strip()]
        chosen = []
        for part in parts:
            option_id = lookup.get(part.lower())
            if option_id is None:
                raise QuizSessionError(
                    f"Question {question['id']} has an invalid option: {part!r}."
                )
            chosen.append(option_id)
        return chosen
    option_id = lookup.get(text.lower())
    if option_id is None:
        raise QuizSessionError(
            f"Question {question['id']} has an invalid option: {text!r}."
        )
    return option_id


def run_terminal(session: QuizSession, stdin=None, stdout=None) -> int:
    reader = stdin
    writer = stdout

    def write(message: str) -> None:
        if writer is None:
            print(message)
        else:
            writer.write(message + "\n")

    def read() -> str:
        if reader is None:
            return input()
        line = reader.readline()
        if line == "":
            raise EOFError
        return line.rstrip("\n")

    write("Quiz answers save automatically. This quiz does not show the answer key.")
    write(HELP)
    while True:
        write(render_question(session))
        try:
            raw = read()
        except EOFError:
            session.save()
            write(f"Saved answers to {session.exercise_dir / 'answers.json'}")
            return 0
        command = raw.strip().lower()
        try:
            if command in {"q", "quit", "finish"}:
                path = session.save()
                write(f"Saved answers to {path}")
                write("Run pytest on this folder to check the answers.")
                return 0
            if command in {"s", "save"}:
                path = session.save()
                write(f"Saved answers to {path}")
                continue
            if command in {"n", "next"}:
                session.save()
                session.go_next()
                continue
            if command in {"p", "prev", "previous"}:
                session.save()
                session.go_previous()
                continue
            if command in {"?", "help"}:
                write(HELP)
                continue
            choice = parse_choice(session, raw)
            session.set_choice(choice)
            session.save()
        except QuizSessionError as error:
            write(str(error))
            continue
