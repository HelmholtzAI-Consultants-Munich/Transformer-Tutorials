"""
Check, remove and restore the answers and solutions in the tutorial notebooks.

On main the notebooks contain the answers. For a course they are removed on the course branch,
and after the course they are put back. This script does all three steps:

    python course_answers.py check            # list everything that would be removed
    python course_answers.py strip            # remove it (run this on the course branch)
    python course_answers.py restore main     # put it back from another branch after the course

What counts as an answer or a solution:

- Answers: the text below a grey "#### Your Answer:" heading, up to the next green heading or the
  end of the cell. The heading stays, so participants can write their answer there.
- Solutions: code cells with the tag "solution" (in Jupyter: View > Cell Toolbar > Tags, or in
  VS Code: the "..." menu of the cell > Add Cell Tag). Their code is replaced by "# Your code here".

"check" also lists what it cannot decide on its own, marked "decide":
- a "Question" without a "#### Your Answer:" heading: if it has an answer, put it under that heading;
- a "Task" whose code cells are not tagged: tag the cells that are the solution, leave the others.
"""

import argparse
import glob
import json
import re
import subprocess
import sys

ANSWER_HEADING = re.compile(r"#### Your Answer:[ \t]*")
NEXT_QUESTION = re.compile(r"\n*<font color=['\"]green['\"]>")
QUESTION = re.compile(r"#### (Question[^\n]*)")
TASK = re.compile(r"#### (Task[^\n]*)")
SOLUTION_TAG = "solution"
SOLUTION_PLACEHOLDER = "# Your code here"


def read_notebook(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_notebook(path, notebook):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(notebook, f, indent=1, ensure_ascii=False)
        f.write("\n")


def text(cell):
    source = cell.get("source", "")
    return "".join(source) if isinstance(source, list) else source


def set_text(cell, value):
    lines = value.split("\n")
    cell["source"] = [line + "\n" for line in lines[:-1]] + ([lines[-1]] if lines[-1] else [])


def is_solution(cell):
    return cell["cell_type"] == "code" and SOLUTION_TAG in cell.get("metadata", {}).get("tags", [])


def find_answers(cell_text):
    """Return (question, start, end) for every answer in a markdown cell; start/end mark the answer text."""
    answers = []
    for heading in ANSWER_HEADING.finditer(cell_text):
        start = heading.end()
        following = NEXT_QUESTION.search(cell_text, start)
        end = following.start() if following else len(cell_text)
        questions = QUESTION.findall(cell_text[: heading.start()])
        answers.append((questions[-1] if questions else "(no question heading)", start, end))
    return answers


def strip_answers(cell_text):
    for _, start, end in reversed(find_answers(cell_text)):
        # Same layout as an empty answer: two blank lines before the next question, nothing at the end
        rest = cell_text[end:].lstrip("\n")
        cell_text = cell_text[:start] + ("\n\n\n" + rest if rest else "")
    return cell_text


def answers_by_question(notebook):
    """Map each question heading to the full text of its cell, to restore answers by question."""
    found = {}
    for cell in notebook["cells"]:
        if cell["cell_type"] == "markdown":
            for question, _, _ in find_answers(text(cell)):
                found[question] = text(cell)
    return found


def check(paths):
    to_remove = 0
    for path in paths:
        cells = read_notebook(path)["cells"]
        lines = []
        for i, cell in enumerate(cells):
            if cell["cell_type"] == "markdown":
                cell_text = text(cell)
                answered = set()
                for question, start, end in find_answers(cell_text):
                    answered.add(question)
                    if cell_text[start:end].strip():
                        lines.append(f"  answer    {question[:90]}")
                        to_remove += 1
                for question in QUESTION.findall(cell_text):
                    if question not in answered:
                        lines.append(f"  decide    {question[:60]}: no '#### Your Answer:' heading, so nothing is removed here")
                for task in TASK.findall(cell_text):
                    code = []
                    for next_cell in cells[i + 1 :]:
                        if next_cell["cell_type"] != "code":
                            break
                        code.append(next_cell)
                    untagged = [c for c in code if not is_solution(c) and text(c).strip()]
                    if untagged:
                        lines.append(f"  decide    {task[:70]}: {len(untagged)} code cell(s) after it are not tagged '{SOLUTION_TAG}'")
            elif is_solution(cell) and text(cell).strip() != SOLUTION_PLACEHOLDER:
                lines.append(f"  solution  cell {i}: {text(cell).strip().splitlines()[0][:80]}")
                to_remove += 1
        if lines:
            print(path)
            print("\n".join(lines))
    print(f"\n{to_remove} answer(s) and solution(s) would be removed by 'strip'.")
    return to_remove


def strip(paths):
    for path in paths:
        notebook = read_notebook(path)
        changed = 0
        for cell in notebook["cells"]:
            if cell["cell_type"] == "markdown":
                new_text = strip_answers(text(cell))
                if new_text != text(cell):
                    set_text(cell, new_text)
                    changed += 1
            elif is_solution(cell) and text(cell).strip() != SOLUTION_PLACEHOLDER:
                set_text(cell, SOLUTION_PLACEHOLDER)
                cell["outputs"] = []
                cell["execution_count"] = None
                changed += 1
        if changed:
            write_notebook(path, notebook)
            print(f"{path}: {changed} cell(s) stripped")


def restore(paths, branch):
    for path in paths:
        try:
            source = json.loads(subprocess.check_output(["git", "show", f"{branch}:{path}"], stderr=subprocess.DEVNULL))
        except subprocess.CalledProcessError:
            print(f"{path}: not on {branch}, skipped (if it was renamed, restore it by hand)")
            continue
        answers = answers_by_question(source)
        solutions = {c["id"]: c for c in source["cells"] if is_solution(c) and "id" in c}
        notebook = read_notebook(path)
        restored, missing = 0, []
        for cell in notebook["cells"]:
            if cell["cell_type"] == "markdown":
                for question, start, end in find_answers(text(cell)):
                    if text(cell)[start:end].strip():
                        continue
                    if question in answers:
                        set_text(cell, answers[question])
                        restored += 1
                    else:
                        missing.append(question)
                    break  # the restored text contains every question of this cell
            elif is_solution(cell) and cell.get("id") in solutions:
                original = solutions[cell["id"]]
                if text(cell) != text(original):
                    cell["source"], cell["outputs"] = original["source"], original.get("outputs", [])
                    cell["execution_count"] = original.get("execution_count")
                    restored += 1
        if restored:
            write_notebook(path, notebook)
        print(f"{path}: {restored} cell(s) restored from {branch}")
        for question in missing:
            print(f"  not found on {branch} (was the question reworded?): {question[:90]}")


def main():
    parser = argparse.ArgumentParser(description="Check, remove and restore the answers and solutions in the notebooks.")
    parser.add_argument("command", choices=["check", "strip", "restore"])
    parser.add_argument("branch", nargs="?", help="for restore: the branch that has the answers, e.g. main")
    parser.add_argument("--notebooks", nargs="+", default=sorted(glob.glob("*.ipynb")), help="default: every notebook in this folder")
    args = parser.parse_args()

    if args.command == "check":
        check(args.notebooks)
    elif args.command == "strip":
        strip(args.notebooks)
        if check(args.notebooks):
            sys.exit("Some answers or solutions are still there, see above.")
    else:
        if not args.branch:
            sys.exit("Give the branch to restore from, e.g.: python course_answers.py restore main")
        restore(args.notebooks, args.branch)


if __name__ == "__main__":
    main()
