"""Coordinator's check of finished chapters: all checks side by side, page images, contact sheets.

    python tools/accept.py 02 07            # tests, lint, terms, readability, figures, coverage, ledger, handover, render, sheets
    python tools/accept.py 02 --no-render   # keep the present _drafts/chNN.pdf
Sheets: _render/accept-chNN/sheet*.png (12 pages each); single pages for reviewers: p-pNN.png there.
"""
import glob, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV = dict(os.environ, PYTHONIOENCODING="utf-8")
for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    ENV.setdefault(_k, "4")  # many chapters are checked side by side: do not let each take all cores


def run(*cmd):
    r = subprocess.run([sys.executable, *cmd], cwd=ROOT, env=ENV, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    return r.returncode, r.stdout + r.stderr


def keep(name, code, out, pattern):
    lines = [s for s in out.splitlines() if re.search(pattern, s) and "WARN" not in s]
    return f"-- {name} (exit {code})\n" + "\n".join("   " + s[:220] for s in lines[:25])


def sheets(n):
    from PIL import Image
    if not os.path.exists(os.path.join(ROOT, "_drafts", f"ch{n}.pdf")):
        return f"-- ERROR sheets: no _drafts/ch{n}.pdf; run tools/draft_iso.py {n} to see the message of LaTeX"
    folder = os.path.join(ROOT, "_render", f"accept-ch{n}")
    os.makedirs(folder, exist_ok=True)
    for f in glob.glob(os.path.join(folder, "*.png")):
        os.remove(f)
    run("tools/pdf_to_png.py", f"_drafts/ch{n}.pdf", os.path.join(folder, "p"), "--pages", "all", "--scale", "1.4")
    files = sorted(glob.glob(os.path.join(folder, "p-*.png")), key=lambda x: int(re.search(r"p(\d+)\.png", x).group(1)))
    import pymupdf
    toc = pymupdf.open(os.path.join(ROOT, "_drafts", f"ch{n}.pdf")).get_toc()
    last = max((i for i, e in enumerate(toc) if e[0] == 1), default=None)      # the chapter is the last level-1 entry
    first = max(toc[last][2], toc[last - 1][2] + 1) if last else 1
    body = files[first - 1:]
    w, h = Image.open(body[0]).size
    w, h = int(w * .86), int(h * .86)
    for k in range(0, len(body), 12):
        s = Image.new("RGB", (w * 6, h * 2), "white")
        for i, x in enumerate(body[k:k + 12]):
            s.paste(Image.open(x).convert("RGB").resize((w, h)), ((i % 6) * w, (i // 6) * h))
        s.save(os.path.join(folder, f"sheet{k // 12}.png"))
    return f"-- sheets: first page of the chapter is image p{first:02d}, {len(body)} pages in _render/accept-ch{n}"


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = sys.argv[1:]
    nn = [f"{int(a):02d}" for a in args if a.isdigit()]
    jobs = []
    with ThreadPoolExecutor(int(os.environ.get("MRI_JOBS", "12"))) as pool:
        for n in nn:
            jobs += [(n, "tests", pool.submit(run, "-m", "pytest", "-q", f"companion/ch{n}"), r"passed|failed|error|FAILED"),
                     (n, "lint", pool.submit(run, "tools/lint_chapter.py", n), rf"chapters.{n}[-/\\]"),
                     (n, "terms", pool.submit(run, "tools/check_terms.py", n), r"."),
                     (n, "readability", pool.submit(run, "tools/check_readability.py", n), rf"ERROR|look|^ch{n}|error\(s\)"),
                     (n, "figures", pool.submit(run, "tools/check_figures.py", f"ch{n}"), r"ERROR|error|WARN|look"),
                     (n, "coverage", pool.submit(run, "tools/check_coverage.py", n), r"covered|not mapped|does not exist|no coverage"),
                     (n, "ledger", pool.submit(run, "tools/check_ledger.py", n), "ERROR")]
        jobs.append(("all", "handover", pool.submit(run, "tools/check_handover.py"), r"ERROR|error|Traceback"))
        if "--no-render" not in args:
            jobs.append(("all", "render", pool.submit(run, "tools/draft_iso.py", *nn), r"=== |pp  |glyph|overflow|page \d"))
        for n, name, job, pattern in jobs:
            print(f"[{n}]", keep(name, *job.result(), pattern))
        for line in pool.map(sheets, nn):
            print(line)


if __name__ == "__main__":
    main()
