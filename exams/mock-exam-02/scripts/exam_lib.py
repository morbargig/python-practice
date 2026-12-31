"""Load mock-exam metadata, selection rules, and scoring.

Student statuses stay UNRESOLVED, PASS, and FAIL.
An infrastructure error is not a student status.
Every subpart is graded automatically.
"""

from __future__ import annotations

import json
from pathlib import Path

EXAM_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = EXAM_ROOT.parents[1]
UNRESOLVED = "UNRESOLVED"
PASS = "PASS"
FAIL = "FAIL"
STUDENT_STATUSES = frozenset({UNRESOLVED, PASS, FAIL})


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def load_exam(exam_root: Path | None = None) -> dict:
    root = exam_root or EXAM_ROOT
    return load_json(root / "exam.json")


def question_map(exam: dict) -> dict[int, dict]:
    return {item["number"]: item for item in exam["questions"]}


def validate_exam_metadata(exam: dict) -> list[str]:
    errors = []
    if exam.get("id") != "mock-exam-02":
        errors.append("exam id must be mock-exam-02")
    if exam.get("official") is not False:
        errors.append("the mock exam must not be marked official")
    if exam.get("durationMinutes") != 270:
        errors.append("duration must be 270 minutes")
    if exam.get("totalPoints") != 100:
        errors.append("total points must be 100")
    questions = exam.get("questions") or []
    numbers = [item.get("number") for item in questions]
    ids = [item.get("id") for item in questions]
    if numbers != list(range(1, 11)):
        errors.append("questions must be numbered 1 through 10")
    if len(ids) != len(set(ids)):
        errors.append("question ids must be unique")
    selection = exam.get("selection") or {}
    expected = {
        "partA": ([1, 2, 3, 4], 3, 12, 36),
        "partB": ([5, 6, 7], 2, 15, 30),
        "partC": ([8, 9, 10], 2, 17, 34),
    }
    total = 0
    for key, (qnums, choose, points_each, part_points) in expected.items():
        part = selection.get(key) or {}
        if part.get("questions") != qnums:
            errors.append(f"{key} questions are incorrect")
        if part.get("choose") != choose:
            errors.append(f"{key} must choose {choose}")
        if part.get("pointsEach") != points_each:
            errors.append(f"{key} points are incorrect")
        if part.get("partPoints") != part_points:
            errors.append(f"{key} part total is incorrect")
        total += part_points
    if total != 100:
        errors.append("section totals must add to 100")
    by_number = question_map(exam) if questions else {}
    expected_subparts = {
        1: [("a", 8, "automated"), ("b", 4, "automated")],
        2: [("a", 6, "automated"), ("b", 6, "automated")],
        3: [("a", 6, "automated"), ("b", 3, "automated"), ("c", 3, "automated")],
        4: [("a", 6, "automated"), ("b", 6, "automated")],
        5: [("a", 5, "automated"), ("b", 6, "automated"), ("c", 4, "automated")],
        6: [("a", 3, "automated"), ("b", 6, "automated"), ("c", 6, "automated")],
        7: [("a", 8, "automated"), ("b", 7, "automated")],
        8: [("a", 8, "automated"), ("b", 3, "automated"), ("c", 6, "automated")],
        9: [("a", 9, "automated"), ("b", 8, "automated")],
        10: [("a", 6, "automated"), ("b", 6, "automated"), ("c", 5, "automated")],
    }
    for number, question in by_number.items():
        if question.get("points") != selection_points(exam, number):
            errors.append(f"question {number} points do not match its section")
        subtotal = sum(part.get("points", 0) for part in question.get("subparts") or [])
        if subtotal != question.get("points"):
            errors.append(f"question {number} subparts must add to {question.get('points')}")
        actual = [
            (part.get("id"), part.get("points"), part.get("assessment"))
            for part in question.get("subparts") or []
        ]
        if actual != expected_subparts.get(number):
            errors.append(f"question {number} subpart points or assessment do not match the paper")
        for part in question.get("subparts") or []:
            if part.get("assessment") != "automated":
                errors.append(f"question {number} subpart {part.get('id')} must use automated assessment")
    return errors


def selection_points(exam: dict, number: int) -> int:
    selection = exam["selection"]
    if number in selection["partA"]["questions"]:
        return selection["partA"]["pointsEach"]
    if number in selection["partB"]["questions"]:
        return selection["partB"]["pointsEach"]
    return selection["partC"]["pointsEach"]


def validate_selection(exam: dict, selection: dict) -> list[str]:
    errors = []
    rules = exam["selection"]
    chosen = []
    for key, field in (("partA", "partA"), ("partB", "partB"), ("partC", "partC")):
        values = selection.get(field) or []
        allowed = set(rules[key]["questions"])
        if len(values) != rules[key]["choose"]:
            errors.append(f"{field} must select exactly {rules[key]['choose']} questions")
        if len(values) != len(set(values)):
            errors.append(f"{field} repeats a question")
        for number in values:
            if number not in allowed:
                errors.append(f"{number} is not allowed in {field}")
        chosen.extend(values)
    if len(chosen) != len(set(chosen)):
        errors.append("a question was selected more than once")
    return errors


def selected_numbers(selection: dict) -> list[int]:
    return list(selection.get("partA") or []) + list(selection.get("partB") or []) + list(selection.get("partC") or [])


def clamp_points(awarded: float, available: float) -> float:
    if awarded < 0:
        return 0
    if awarded > available:
        return available
    return awarded


def score_question(question: dict, status: str | None, test_outcomes: dict[str, str], manual_grades: dict | None = None) -> dict:
    """Score one selected question.

    Coding subparts award full points only when every named test passed.
    A proportional quiz subpart awards points for each passed quiz test.
    Unanswered or wrong quiz tests receive zero points for that item.
    """
    automated_available = 0
    automated_awarded = 0.0
    quiz_correct = 0
    quiz_incorrect = 0
    quiz_unanswered = 0
    subparts = []
    for part in question["subparts"]:
        record = {
            "id": part["id"],
            "points": part["points"],
            "assessment": part["assessment"],
            "awarded": 0,
            "pending": False,
        }
        automated_available += part["points"]
        names = part.get("tests") or []
        outcomes = [test_outcomes.get(name) for name in names]
        passed = sum(outcome == "passed" for outcome in outcomes)
        if part.get("scoring") == "proportional" and names:
            awarded = part["points"] * passed / len(names)
            record["awarded"] = awarded
            automated_awarded += awarded
            quiz_correct += passed
            quiz_incorrect += sum(outcome == "failed" for outcome in outcomes)
            quiz_unanswered += sum(outcome not in {"passed", "failed"} for outcome in outcomes)
        elif names and all(outcome == "passed" for outcome in outcomes):
            record["awarded"] = part["points"]
            automated_awarded += part["points"]
            if any(name.startswith("test_quiz_") or name.endswith("_choice") for name in names):
                quiz_correct += len(names)
        elif any(name.startswith("test_quiz_") or name.endswith("_choice") for name in names):
            quiz_incorrect += sum(outcome == "failed" for outcome in outcomes)
            quiz_unanswered += sum(outcome not in {"passed", "failed"} for outcome in outcomes)
            quiz_correct += passed
        subparts.append(record)
    awarded = clamp_points(automated_awarded, question["points"])
    return {
        "number": question["number"],
        "id": question["id"],
        "title": question["title"],
        "section": question["section"],
        "status": status,
        "points": question["points"],
        "automatedAvailable": automated_available,
        "manualAvailable": 0,
        "automatedAwarded": automated_awarded,
        "manualAwarded": 0,
        "awarded": awarded,
        "provisionalAutomated": automated_awarded,
        "manualPending": False,
        "quizCorrect": quiz_correct,
        "quizIncorrect": quiz_incorrect,
        "quizUnanswered": quiz_unanswered,
        "subparts": subparts,
    }
