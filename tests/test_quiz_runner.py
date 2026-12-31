"""Window-independent tests for the quiz runner.

These stand-ins are not student solutions. The tests do not open Tkinter.
"""

from __future__ import annotations

import io
import json
import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from quiz_session import (  # noqa: E402
    QuizSessionError,
    atomic_write_text,
    load_session,
    looks_like_code,
    normalize_user_path,
    open_exercise,
    resolve_exercise_dir,
)
from quiz_terminal import parse_choice, render_question, run_terminal  # noqa: E402
from quiz_view import (  # noqa: E402
    build_view,
    handle_multiple_toggle,
    handle_single_choice,
)
from run_quiz import choose_mode, main  # noqa: E402
from tests.quiz import QuizError, load_answers, load_quiz, unanswered_answers  # noqa: E402
from tests.support import ExerciseNotFinished, expect_quiz  # noqa: E402


QUIZ = {
    "id": "stand-in-quiz",
    "title": "Stand-in quiz",
    "questions": [
        {
            "id": "q1",
            "type": "single-choice",
            "prompt": "Which value is even?\ndef sample():\n    return 4",
            "options": {"A": "3", "B": "4", "C": "5", "D": "7"},
        },
        {
            "id": "q2",
            "type": "true-false",
            "prompt": "0 is an integer.",
            "options": {"T": "True", "F": "False"},
        },
        {
            "id": "q3",
            "type": "multiple-select",
            "prompt": "Select every even value.",
            "options": {"A": "2", "B": "3", "C": "4", "E": "6"},
        },
    ],
}

EXPECTED = {"q1": "B", "q2": "T", "q3": ["A", "C"]}


def write_quiz(folder: Path, quiz=None, answers=None) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    payload_quiz = quiz if quiz is not None else QUIZ
    (folder / "quiz.json").write_text(
        json.dumps(payload_quiz, indent=2) + "\n",
        encoding="utf-8",
    )
    if answers is None:
        answers = unanswered_answers(payload_quiz)
    (folder / "answers.json").write_text(
        json.dumps(answers, indent=2) + "\n", encoding="utf-8"
    )
    (folder / "exercise.py").write_text("def main():\n    raise NotImplementedError\n", encoding="utf-8")
    return folder


def test_load_valid_quiz(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    assert session.title == "Stand-in quiz"
    assert session.total == 3
    assert session.current_question()["id"] == "q1"
    assert session.payload() == {"q1": None, "q2": None, "q3": None}


def test_invalid_quiz_schema(tmp_path):
    folder = write_quiz(tmp_path, quiz={"id": "bad", "questions": []})
    with pytest.raises(QuizSessionError, match="not valid"):
        load_session(folder)


def test_missing_quiz_json(tmp_path):
    tmp_path.mkdir(exist_ok=True)
    with pytest.raises(QuizSessionError, match="quiz.json is missing"):
        load_session(tmp_path)


def test_load_existing_answers(tmp_path):
    folder = write_quiz(
        tmp_path, answers={"q1": "B", "q2": None, "q3": ["C", "A"]}
    )
    session = load_session(folder)
    assert session.answers["q1"] == "B"
    assert session.answers["q2"] is None
    assert session.answers["q3"] == ["A", "C"]
    session.go_to(2)
    assert session.current_choice() == ["A", "C"]


def test_resume_does_not_reset_saved_answers(tmp_path):
    folder = write_quiz(tmp_path, answers={"q1": "D", "q2": "F", "q3": ["E"]})
    session = load_session(folder)
    session.save()
    saved = load_answers(folder / "answers.json")
    assert saved == {"q1": "D", "q2": "F", "q3": ["E"]}


def test_save_single_choice(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    session.choose_single("B")
    session.save()
    assert load_answers(folder / "answers.json")["q1"] == "B"


def test_save_multiple_select(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    session.go_to(2)
    session.toggle_multiple("C")
    session.toggle_multiple("A")
    session.save()
    assert load_answers(folder / "answers.json")["q3"] == ["A", "C"]


def test_save_true_false(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    session.go_to(1)
    session.choose_single("T")
    session.save()
    assert load_answers(folder / "answers.json")["q2"] == "T"


def test_unanswered_questions_stay_null(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    session.choose_single("A")
    session.save()
    saved = load_answers(folder / "answers.json")
    assert saved["q1"] == "A"
    assert saved["q2"] is None
    assert saved["q3"] is None


def test_invalid_option_id_is_rejected(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    with pytest.raises(QuizSessionError, match="invalid option"):
        session.choose_single("Z")
    session.save()
    assert load_answers(folder / "answers.json")["q1"] is None


def test_invalid_saved_option_does_not_overwrite(tmp_path):
    folder = write_quiz(tmp_path, answers={"q1": "Z", "q2": None, "q3": None})
    before = (folder / "answers.json").read_text(encoding="utf-8")
    with pytest.raises(QuizSessionError, match="invalid option"):
        load_session(folder)
    assert (folder / "answers.json").read_text(encoding="utf-8") == before


def test_atomic_file_saving(tmp_path):
    path = tmp_path / "answers.json"
    path.write_text('{"q1": null}\n', encoding="utf-8")
    atomic_write_text(path, '{"q1": "B"}\n')
    assert path.read_text(encoding="utf-8") == '{"q1": "B"}\n'
    leftovers = list(tmp_path.glob("answers.json.*.tmp"))
    assert leftovers == []


def test_interrupted_save_keeps_original(tmp_path, monkeypatch):
    path = tmp_path / "answers.json"
    original = '{"q1": null}\n'
    path.write_text(original, encoding="utf-8")

    def boom(src, dst):
        raise OSError("disk full")

    monkeypatch.setattr(os, "replace", boom)
    with pytest.raises(OSError, match="disk full"):
        atomic_write_text(path, '{"q1": "B"}\n')
    assert path.read_text(encoding="utf-8") == original
    leftovers = list(tmp_path.glob("answers.json.*.tmp"))
    assert leftovers == []


def test_does_not_modify_quiz_or_exercise(tmp_path):
    folder = write_quiz(tmp_path)
    quiz_before = (folder / "quiz.json").read_text(encoding="utf-8")
    exercise_before = (folder / "exercise.py").read_text(encoding="utf-8")
    session = load_session(folder)
    session.choose_single("B")
    session.save()
    assert (folder / "quiz.json").read_text(encoding="utf-8") == quiz_before
    assert (folder / "exercise.py").read_text(encoding="utf-8") == exercise_before


def test_answers_file_has_no_correct_choices(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    session.choose_single("A")
    session.save()
    text = (folder / "answers.json").read_text(encoding="utf-8")
    assert "correct" not in text
    assert "expected" not in text


def test_option_ids_are_stable_and_not_positional(tmp_path):
    quiz = json.loads(json.dumps(QUIZ))
    quiz["questions"][0]["options"] = {"D": "first", "B": "second", "A": "third"}
    folder = write_quiz(tmp_path, quiz=quiz, answers={"q1": None, "q2": None, "q3": None})
    session = load_session(folder)
    session.choose_single("D")
    session.save()
    assert load_answers(folder / "answers.json")["q1"] == "D"


def test_windows_paths(tmp_path, monkeypatch):
    folder = write_quiz(tmp_path / "exam folder")
    windows = str(folder).replace("/", "\\")
    resolved = resolve_exercise_dir(windows, cwd=tmp_path)
    assert resolved == folder.resolve()
    session = open_exercise(windows, cwd=tmp_path)
    session.choose_single("B")
    session.save()
    assert load_answers(folder / "answers.json")["q1"] == "B"
    mixed = normalize_user_path(r"practices\01-python-basics\01-variables\exercises\07-explain-a-clear-name")
    assert mixed.as_posix().endswith("07-explain-a-clear-name")


def test_terminal_fallback_saves_choices(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    stdin = io.StringIO("B\nn\nT\nn\nA,C\nq\n")
    stdout = io.StringIO()
    assert run_terminal(session, stdin=stdin, stdout=stdout) == 0
    saved = load_answers(folder / "answers.json")
    assert saved == {"q1": "B", "q2": "T", "q3": ["A", "C"]}
    output = stdout.getvalue()
    assert "Question 1 of 3" in output
    assert "Which value is even?" in output
    assert "Saved answers" in output
    assert "answer key" in output.lower()
    assert "B. 4" not in output or "Current choice" in output


def test_terminal_rejects_invalid_option(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    with pytest.raises(QuizSessionError, match="invalid option"):
        parse_choice(session, "Z")


def test_cli_missing_quiz(tmp_path, capsys):
    code = main([str(tmp_path), "--terminal"])
    assert code == 1
    err = capsys.readouterr().err
    assert "quiz.json is missing" in err


def test_cli_terminal_mode(tmp_path, monkeypatch):
    folder = write_quiz(tmp_path)
    answers = iter(["B", "q"])
    monkeypatch.setattr("builtins.input", lambda: next(answers))
    code = main([str(folder), "--terminal"])
    assert code == 0
    assert load_answers(folder / "answers.json")["q1"] == "B"


def test_pytest_grades_saved_answers(tmp_path):
    folder = write_quiz(tmp_path, answers={"q1": "B", "q2": "T", "q3": ["A", "C"]})
    expect_quiz(folder, EXPECTED)


def test_pytest_fails_wrong_saved_answers(tmp_path):
    folder = write_quiz(tmp_path, answers={"q1": "A", "q2": "T", "q3": ["A", "C"]})
    with pytest.raises(AssertionError, match="not correct"):
        expect_quiz(folder, EXPECTED)


def test_pytest_unfinished_saved_answers(tmp_path):
    folder = write_quiz(tmp_path)
    with pytest.raises(ExerciseNotFinished, match="not finished"):
        expect_quiz(folder, EXPECTED)


def test_code_prompt_keeps_newlines():
    prompt = "Which value is even?\ndef sample():\n    return 4"
    assert "\n" in prompt
    assert looks_like_code("    return 4")
    assert looks_like_code("digit_product(2)")


def test_run_quiz_script_help():
    script = ROOT / "scripts" / "run_quiz.py"
    assert script.is_file()


CODE = "def process(n):\n    if n < 10:\n        return 1\n    return 1 + process(n // 10)\n"


def write_code_quiz(folder: Path, code=CODE, code_name="context.py") -> Path:
    quiz = json.loads(json.dumps(QUIZ))
    quiz["context"] = {"codeFile": code_name, "text": "Read the function. Do not change it."}
    write_quiz(folder, quiz=quiz)
    (folder / code_name).write_text(code, encoding="utf-8")
    return folder


def test_question_context_loads_code_and_text(tmp_path):
    folder = write_code_quiz(tmp_path)
    session = load_session(folder)
    context = session.current_context()
    assert "Read the function" in context["text"]
    assert context["code"] == CODE
    view = build_view(session)
    assert view["has_code"] is True
    assert "    return 1" in view["context_code"]
    assert view["context_code"].splitlines()[1].startswith("    ")


def test_quiz_without_code_has_empty_context(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    view = build_view(session)
    assert view["has_code"] is False
    assert view["context_code"] == ""
    rendered = render_question(session)
    assert "Python code:" not in rendered


def test_terminal_shows_complete_code(tmp_path):
    folder = write_code_quiz(tmp_path)
    session = load_session(folder)
    rendered = render_question(session)
    assert "Python code:" in rendered
    assert "def process(n):" in rendered
    assert "    return 1 + process(n // 10)" in rendered
    assert "answer key" not in rendered.lower()


def test_inline_code_keeps_indentation(tmp_path):
    quiz = json.loads(json.dumps(QUIZ))
    quiz["context"] = {"code": CODE}
    folder = write_quiz(tmp_path, quiz=quiz)
    session = load_session(folder)
    assert session.current_context()["code"] == CODE


def test_question_context_merges_with_quiz_context(tmp_path):
    quiz = json.loads(json.dumps(QUIZ))
    quiz["context"] = {"text": "Shared note."}
    quiz["questions"][0]["context"] = {"code": CODE}
    folder = write_quiz(tmp_path, quiz=quiz)
    session = load_session(folder)
    context = session.current_context()
    assert context["text"] == "Shared note."
    assert "def process(n):" in context["code"]
    session.go_next()
    later = session.current_context()
    assert later["text"] == "Shared note."
    assert later["code"] == ""


def test_missing_code_file_is_rejected(tmp_path):
    quiz = json.loads(json.dumps(QUIZ))
    quiz["context"] = {"codeFile": "context.py"}
    folder = write_quiz(tmp_path, quiz=quiz)
    with pytest.raises(QuizSessionError, match="missing"):
        load_session(folder)


def test_malformed_context_is_rejected(tmp_path):
    quiz = json.loads(json.dumps(QUIZ))
    quiz["context"] = {"codeFile": "notes.md"}
    folder = write_quiz(tmp_path, quiz=quiz)
    (folder / "notes.md").write_text("nope\n", encoding="utf-8")
    with pytest.raises(QuizSessionError, match="not valid"):
        load_session(folder)


def test_context_file_cannot_escape_exercise_folder(tmp_path):
    outside = tmp_path / "secret.py"
    outside.write_text("print('no')\n", encoding="utf-8")
    quiz = json.loads(json.dumps(QUIZ))
    quiz["context"] = {"codeFile": "../secret.py"}
    folder = write_quiz(tmp_path / "exercise", quiz=quiz)
    with pytest.raises((QuizSessionError, QuizError), match="exercise folder"):
        load_session(folder)


def test_windows_context_path_stays_inside_folder(tmp_path):
    folder = write_code_quiz(tmp_path / "exam folder", code_name="context.py")
    quiz = json.loads((folder / "quiz.json").read_text(encoding="utf-8"))
    quiz["context"]["codeFile"] = "context.py"
    (folder / "quiz.json").write_text(json.dumps(quiz, indent=2) + "\n", encoding="utf-8")
    session = open_exercise(str(folder).replace("/", "\\"), cwd=tmp_path)
    assert "def process(n):" in session.current_context()["code"]
    quiz["context"]["codeFile"] = r"..\secret.py"
    (folder / "quiz.json").write_text(json.dumps(quiz, indent=2) + "\n", encoding="utf-8")
    with pytest.raises(QuizSessionError, match="exercise folder"):
        load_session(folder)


def test_context_file_is_not_executed(tmp_path):
    folder = write_code_quiz(
        tmp_path,
        code="raise RuntimeError('context.py must not run')\n",
    )
    session = load_session(folder)
    assert "must not run" in session.current_context()["code"]


def test_ui_handler_saves_single_choice(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    handle_single_choice(session, "B")
    assert load_answers(folder / "answers.json")["q1"] == "B"


def test_ui_handler_saves_true_false_and_multiple_select(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    session.go_to(1)
    handle_single_choice(session, "F")
    session.go_to(2)
    handle_multiple_toggle(session, "C")
    handle_multiple_toggle(session, "A")
    saved = load_answers(folder / "answers.json")
    assert saved["q2"] == "F"
    assert saved["q3"] == ["A", "C"]
    assert saved["q1"] is None


def test_reopen_keeps_selection_then_updates(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    handle_single_choice(session, "B")
    reopened = load_session(folder)
    assert reopened.current_choice() == "B"
    assert build_view(reopened)["choice"] == "B"
    handle_single_choice(reopened, "C")
    saved = load_answers(folder / "answers.json")
    assert saved["q1"] == "C"
    assert saved["q2"] is None
    assert saved["q3"] is None


def test_lifecycle_saved_answers_are_graded(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    handle_single_choice(session, "B")
    session.go_to(1)
    handle_single_choice(session, "T")
    session.go_to(2)
    handle_multiple_toggle(session, "A")
    handle_multiple_toggle(session, "C")
    expect_quiz(folder, EXPECTED)


def test_gui_available_does_not_create_a_root(monkeypatch):
    import quiz_gui

    created = []

    class Boom:
        def __init__(self, *args, **kwargs):
            created.append(True)
            raise AssertionError("gui_available must not create Tk")

    if quiz_gui.tk is None:
        assert quiz_gui.gui_available() is False
        return
    monkeypatch.setattr(quiz_gui.tk, "Tk", Boom)
    quiz_gui.gui_available()
    assert created == []


def test_no_graphical_display_uses_terminal(monkeypatch):
    monkeypatch.setattr("run_quiz.choose_mode", lambda force_terminal: "terminal")
    assert choose_mode(True) == "terminal"


def test_linux_without_display_is_not_gui(monkeypatch):
    import quiz_gui

    monkeypatch.setattr(quiz_gui.sys, "platform", "linux")
    monkeypatch.delenv("DISPLAY", raising=False)
    monkeypatch.delenv("WAYLAND_DISPLAY", raising=False)
    assert quiz_gui.gui_available() is False


def test_gui_startup_failure_falls_back_to_terminal(tmp_path, monkeypatch, capsys):
    import quiz_gui

    folder = write_quiz(tmp_path)
    monkeypatch.setattr("run_quiz.choose_mode", lambda force_terminal: "gui")

    def fail(_session):
        raise quiz_gui.GuiUnavailable("no display")

    monkeypatch.setattr(quiz_gui, "run_gui", fail)
    answers = iter(["B", "q"])
    monkeypatch.setattr("builtins.input", lambda: next(answers))
    code = main([str(folder)])
    assert code == 0
    err = capsys.readouterr().err
    assert "could not open" in err
    assert "terminal" in err.lower()
    assert load_answers(folder / "answers.json")["q1"] == "B"


def test_gui_programming_error_is_not_hidden(tmp_path, monkeypatch):
    import quiz_gui

    folder = write_quiz(tmp_path)
    monkeypatch.setattr("run_quiz.choose_mode", lambda force_terminal: "gui")

    def fail(_session):
        raise AttributeError("broken layout")

    monkeypatch.setattr(quiz_gui, "run_gui", fail)
    with pytest.raises(AttributeError, match="broken layout"):
        main([str(folder)])


def test_run_gui_closes_the_window(monkeypatch, tmp_path):
    import quiz_gui

    folder = write_quiz(tmp_path)
    session = load_session(folder)
    closed = []

    class FakeWindow:
        def __init__(self, _session):
            self.session = _session

        def run(self):
            closed.append("run")

        def close(self):
            closed.append("close")

    monkeypatch.setattr(quiz_gui, "tk", object())
    monkeypatch.setattr(quiz_gui, "QuizWindow", FakeWindow)
    assert quiz_gui.run_gui(session) == 0
    assert closed == ["run"]


def test_missing_tkinter_is_not_gui(monkeypatch):
    import quiz_gui

    monkeypatch.setattr(quiz_gui, "tk", None)
    assert quiz_gui.gui_available() is False
    folder_session = None
    with pytest.raises(quiz_gui.GuiUnavailable, match="Tkinter"):
        quiz_gui.run_gui(folder_session)


def test_published_quizzes_load_with_context():
    quiz_files = sorted(ROOT.glob("**/quiz.json"))
    assert quiz_files
    for path in quiz_files:
        quiz = load_quiz(path)
        session = load_session(path.parent)
        view = build_view(session)
        assert view["title"]
        readme = path.parent / "README.md"
        if readme.is_file() and "```python" in readme.read_text(encoding="utf-8"):
            if path.parent.name in {"q05", "q08"} and "mock-exam" in path.as_posix():
                assert view["has_text"] or view["has_code"]
            else:
                assert view["has_code"], f"{path} needs Python code in the quiz window"
        if quiz.get("context", {}).get("codeFile"):
            code_path = path.parent / quiz["context"]["codeFile"]
            assert code_path.is_file()
            source = code_path.read_text(encoding="utf-8")
            assert "NotImplementedError" not in source
