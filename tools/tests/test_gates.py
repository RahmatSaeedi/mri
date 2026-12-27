"""Do the gates find a fault? Each test plants one in a copy of the book.

    python -m pytest -q tools/tests

"0 problems" is only worth something if the check would have seen the problem. The copy
holds the sources only, so the book itself is never touched. The faults are planted in
the first section file of the model chapter: when you delete it, name one of your own
chapters and its files in the constants below (the tests are skipped until then).
"""
import os
import shutil
import subprocess
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LESSON = "chapters/02/_02-a-amplitude.qmd"
CLOSING = "chapters/02/_02-z-closing.qmd"
PARTS = ["_quarto.yml", "_quarto-full.yml", "index.qmd", "references.bib", "chapters",
         "appendices", "companion", "data", "diagrams", "glossary", "outline", "theme", "tools"]

pytestmark = pytest.mark.skipif(not os.path.exists(os.path.join(ROOT, LESSON)),
                                reason="the model chapter was deleted: see the docstring")


@pytest.fixture
def book(tmp_path):
    for part in PARTS:
        src = os.path.join(ROOT, part)
        if os.path.isdir(src):
            shutil.copytree(src, tmp_path / part, ignore=shutil.ignore_patterns(
                "__pycache__", "tests", "*.pdf", "*.svg", "*.png"))
        elif os.path.exists(src):
            shutil.copy2(src, tmp_path / part)
    return tmp_path


def run(book, tool, *args):
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")
    p = subprocess.run([sys.executable, str(book / "tools" / tool), *args], cwd=book, env=env,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    return p.returncode, p.stdout + p.stderr


def add(book, path, text):
    with open(book / path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write("\n" + text + "\n")


def swap(book, path, old, new):
    text = (book / path).read_text(encoding="utf-8")
    assert old in text, f"the text to replace is no longer in {path}: {old}"
    (book / path).write_text(text.replace(old, new), encoding="utf-8", newline="\n")


def test_clean_copy_passes(book):
    for tool in ("lint_chapter.py", "check_terms.py", "check_claims.py", "check_ledger.py",
                 "check_handover.py", "check_readability.py", "check_coverage.py"):
        code, out = run(book, tool)
        assert code == 0, f"{tool} fails on the untouched book:\n{out}"


@pytest.mark.parametrize("tool, text", [
    ("lint_chapter.py", "متن @sec-ch02-nowhere متن."),               # undefined label
    ("lint_chapter.py", "## عنوان {#sec-ch02-a-amplitude}"),         # duplicate label
    ("lint_chapter.py", "رابطه $a\times b$ است."),                   # \t of \times became a TAB
    ("lint_chapter.py", "واژه ي عربي."),                             # Arabic letters
    ("lint_chapter.py", "به گزارش [@nobody2020] متن."),              # citation without an entry
    ("check_claims.py", "«یک جمله کامل، با اصطلاح دقیق» و [«term»]{.ltr}"),
    ("check_terms.py", "## سرنوشت نوسان {#sec-ch02-c-fate}"),        # nickname in a heading
    ("check_ledger.py", "فرض [A-999]{.ltr} را ببینید."),             # id without an entry
    ("check_readability.py", "نوسان میرا است [A-001]{.ltr}."),       # ledger id in a lesson
])
def test_planted_fault_is_found(book, tool, text):
    add(book, LESSON, text)
    code, out = run(book, tool)
    assert code != 0, f"{tool} did not see: {text}\n{out}"


def test_uncovered_plan_item_is_found(book):
    swap(book, "outline/coverage.yml", "sec-ch02-b-period", "sec-ch02-b-gone")
    assert run(book, "check_coverage.py")[0] != 0


def test_term_never_introduced_is_found(book):
    with open(book / "glossary/terms-fa-en.csv", "a", encoding="utf-8", newline="\n") as fh:
        fh.write("resonance,تشدید,,,2\n")
    code, out = run(book, "check_terms.py")
    assert "تشدید" in out, out


def test_outline_change_without_stubs_is_found(book):
    add(book, "outline/chapters.yml", "  - {n: 3, slug: new, title_fa: \"تازه\", title_en: New}")
    assert run(book, "gen_stubs.py", "--check")[0] != 0


def test_number_nobody_printed_is_reported(book):
    add(book, CLOSING, "مقدار $0.123457$ است.")
    assert "0.123457" in run(book, "check_numbers.py", "2")[1]


def test_lost_character_is_found(book):
    log = book / "x.log"
    log.write_text("Missing character: There is no ⁻ (U+207B) in font Vazirmatn:mode=node!\n",
                   encoding="utf-8")
    assert run(book, "check_glyphs.py", str(log))[0] != 0


def test_missing_figure_is_found(book):
    code, out = run(book, "check_figures.py")   # the copy has no built figures at all
    assert code != 0, out


def test_volume_without_appendices_has_no_empty_key(book):
    """Quarto rejects `appendices:` with nothing under it."""
    (book / "outline/chapters.yml").write_text(
        'parts:\n  - title_fa: "یک"\n    id: I\n    chapters:\n'
        '      - {n: 2, slug: model-chapter, title_fa: "دو"}\n'
        'volumes:\n  - {n: 1, chapters: "2-2", parts: [I]}\n', encoding="utf-8")
    code = "import sys; sys.path.insert(0, 'tools'); import build_volume as b; b.write_profile(1)"
    subprocess.run([sys.executable, "-c", code], cwd=book, check=True)
    profile = (book / "_quarto-vol.yml").read_text(encoding="utf-8")
    assert "02-model-chapter" in profile and "\n  appendices:\n" not in profile
