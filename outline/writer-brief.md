# Brief for the writer of a chapter

One writer per chapter: plans, writes, draws, programs and corrects. Do not hand lessons
to helpers and do not edit other chapters. Think like the best teacher you ever had.

## Read first, in this order

1. `outline/readability-standard.md`. It wins over every other file on style.
2. The model lessons, first as a reader, then as a writer (named in the standard).
3. `outline/decisions.md` (the author's words) and `outline/story.md`.
4. The openings and summaries of the chapters before and after yours.
5. The glossary rows of your chapter, and `outline/status.md` for changes that other
   chapters owe to yours (the carry list).

## Plan before writing: `outline/plans/chNN-plan.md`

Start from `templates/plans/chapter-plan.md`: every item of the book plan with its lesson;
one row per lesson (question, idea, wrong guess, picture, terms); the opening puzzle and
where its answer stands. If an older version of the chapter exists, also the **knowledge
inventory**: one line for every derivation, method, result, limit and piece of data, each
with its new home. "Too hard" is not a destination: teach it in smaller steps or put it
one layer down.

## Write

- Write each lesson **new**, from the plan. Do not patch old sentences.
- Programs and tests first (`companion/chNN/`): every formula against a hand calculation.
  Constants come from `data/constants.yml`, values of other chapters by name
  (`companion/bookdata.py`). Never edit a file in `expected/` to match the text.
- Say for each lesson, before writing it: what each symbol is physically and measured from
  what; what happens in an extreme case. Draw the situation: a wrong idea often cannot be
  drawn.
- A simplified sentence must still be true. If it needs "in this range", write that.
- «مرز دانش» only from a source you opened. Cite what you read: if a report quotes an
  older paper, cite the report and name the chain in words.
- Shared files (glossary, outline, story, standard, appendices, theme, tools) belong to
  the coordinator. Propose changes in your report.

## Faults that return: look for each one before you report

1. A true number with a false conclusion, or a cause that nobody tested.
2. Two values compared on different assumptions.
3. A necessary condition written as if it were sufficient.
4. A number quoted without the case it belongs to.
5. A rule that the chapter's own table disproves.
6. Agreement that comes from two errors cancelling, or from one route used twice.
7. "Nobody has measured this", written without a search.
8. The last page not answering the first.
9. Caption, figure and text disagreeing.
10. A word or symbol used before it is explained, often in a figure.
11. One letter with four meanings.
12. A correction made in the lesson but not in the map, summary, answers, exercises or
    appendix. Search in Persian digits, Latin digits, scientific notation and rounded
    forms, and search for the claim in words.
13. Contradiction with a neighbouring chapter.
14. A long middle with no person, picture or question.

After each Part the coordinator adds the faults that returned. This is how the method
improves.

## Before you report

- [ ] The last page answers the first, for the same quantity.
- [ ] Each key idea, caption, heading and summary line is true and clear when read alone.
- [ ] Every term is introduced once, in bold, with its English name, and then used.
- [ ] Every conclusion follows from printed numbers; every named cause was tested.
- [ ] Every check says what differs between the two routes, and what it does not show.
- [ ] Every item of the plan and of the inventory has its home.
- [ ] `python tools/check_book.py` and `python tools/check_figures.py` pass.
- [ ] `python tools/draft.py NN --to pdf` was run after the last edit, no character was
      lost, `python tools/check_overflow.py _drafts/chNN.pdf` reports 0, and you looked at
      every changed page as an image (`tools/pdf_to_png.py`).
- [ ] Changes that other chapters need are listed in your report.

Report in under 400 words: what is done, what you could not check, what others must change.

---

# For this book (MRI, 77 chapters): binding additions

## Where things are

- Old chapter: `_first_draft/chapters/NN-*.qmd` (read-only; also its figures in `_first_draft/diagrams/`). Read ALL of
  it, for knowledge, never for sentences. Its glossary and appendices: `_first_draft/appendices/`.
- You write: `chapters/NN-slug.qmd` (main file: `# title {#sec-chNN}`, opening, map, includes; **no YAML title**; it
  replaces the old text in place) and `chapters/NN/_NN-x-name.qmd`; `diagrams/chNN-*.tex`; `companion/chNN/`;
  `outline/plans/chNN-plan.md` and `chNN-coverage.yml` (rows `- {id: chNN-b1, kind: bullet, text: "...", sections:
  [sec-chNN-a-x]}`, one per objective in `outline/chapters.yml`, plus the main methods of the old chapter).
- Words settled for the whole book: `outline/decisions.md`, section 2. Physics conventions, the two machines and the
  people: `outline/story.md`. Facts of 2026: `outline/facts/*.md` (what changed since the first draft, with sources).
- Glossary: `python tools/add_term.py --find WORD` before using a term; new rows with `python tools/add_term.py
  FILE.csv` (put `first_chapter` = your chapter on the terms your chapter teaches, also on existing rows without one).
- References: `python tools/add_ref.py --find WORD`; new ones with `python tools/add_ref.py FILE.bib`. Never edit
  `refs.bib` or the glossary by hand. Every entry says in `note` when it was opened and what was read.
- Links to other chapters only as `@sec-chMM` (whole chapter: the old lesson labels are disappearing), about one or
  two in a lesson. In a draft they print as `?@sec-…`; that is expected.
- Titles of chapters come from `outline/chapters.yml`; write yours without ezafe marks and with the settled words.

## Update what is inaccurate

The author asked for this explicitly. The first draft was written in mid-2026 by an AI, largely from memory, with 21
references. Treat each statement as a claim to test:

1. **Physics and formulas**: re-derive; check units and limits. Check typical values (T1, T2, conductivities, critical
   currents, helium properties) against a source that you open.
2. **Products, records, software versions, prices, standards, laws, clinical guidance**: only from
   `outline/facts/` or a page you opened yourself (WebSearch, then read the page). State the year in the sentence. What
   you cannot confirm is deleted, or written without the specific claim.
3. **References**: a citation of the first draft counts as unread until you opened it. Several may not exist or may
   not say what is claimed. Remove those.
4. **Code**: run it with the current version of the library, in a virtual environment outside the project. Print the
   version in the data section.
5. Keep a table «corrected» in your plan: old statement, what is wrong, new statement, source. The author will read it.

Never send the author's name, e-mail or the project's name to any site.

## Size and figures

No target length. For orientation only: 5 to 10 lessons, each with its figure, and clearly fewer words than the old
chapter while every item of the inventory has a home. Figures: `python tools/new_figure.py chNN-name`, one accent idea
per figure, labels at 8 pt or more in print, plot data from `diagrams/data/chNN-*.csv` written by the companion code.
Colours: c1 $B_0$/longitudinal, c2 RF/$B_1$/transverse, c3 gradients, c4 reconstruction/data, c5 limit, fault, hazard.
Include them as `![caption](/diagrams/chNN-name.svg){#fig-chNN-name width=90%}`.

The last chapter of a volume (10, 19, 28, 37, 43, 49, 56, 61, 66, 72, 77) also carries the design studio of the volume,
`_NN-s-studio.qmd`, built on `templates/plans/design-studio.md`.

## Commands (all from the project root; `PYTHONIOENCODING=utf-8`)

    python tools/lint_chapter.py NN; python tools/check_terms.py NN --against _first_draft/chapters
    python tools/check_readability.py NN; python tools/check_figures.py chNN
    python -m pytest -q companion/chNN
    python tools/draft_iso.py NN          # NOT draft.py: isolated, several writers at once; about 60 s
    python tools/pdf_to_png.py _drafts/chNN.pdf OUT --pages all      # then look at the pages (at most 8 images a call)

- `check_book.py` shows errors of chapters not yet rewritten: look only at your own.
- Run independent commands side by side in one call. A program of yours finishes within about a minute.
- Scratch files go to `_render/scratch-chNN/`, nowhere else. Never touch `_first_draft/`, other chapters, `git`.
- LaTeX through scripts gets damaged: write files with the Write tool, or exact replacements in raw strings.
- `|` and `$` inside a table cell's math: `\lvert … \rvert`, `\mid`.

## Learned from the pilot (Ch 11 is the model: read its files before you write)

- Emphasis is `**bold**`; `*italic*` cannot be seen in Persian. Bold vectors: `\mathbf M`, `\boldsymbol\mu`.
- Numbers in prose have Persian digits and «٫» (۰٫۱). Latin digits only inside `$…$` and in table cells.
- Units of a table go into the header or the first column. `check_overflow` does not see two cells that overlap: look at
  each table on the page.
- A short line with formulas inside the sentence stretches badly: move the formula to a display.
- Assumptions chosen for teaching: rows in `outline/plans/chNN-ledger.yml` (ids from `outline/ledger.yml`), and the
  coverage list in `outline/plans/chNN-coverage.yml`. The checkers read both places; no one merges them.
- Relaxation times, proton densities: only from `outline/facts/physics-clinical.md`, section 1. Constants of nature:
  `data/constants.yml`. Values of the two machines: `outline/story.md`.

### Ten recurring faults of language (now → better)

1. **Adverb or adjective before the verb.** «به دور میدان مؤثر کج می‌چرخد» → «به دور میدان مؤثر، که کج است، می‌چرخد».
2. **No ezafe mark, so guard the noun chain** with a comma, «یعنی» or another order. «خطای بسامد میدان مؤثر را کج می‌کند» → «اگر بسامد خطا داشته باشد، میدان مؤثر کج می‌شود».
3. **«تنها»، «کند»، «گویی»، «بیشتر» have two readings.** «مقدارهای هسته تنها در برخی جدول‌ها» → «مقدارهای هسته آزاد در برخی جدول‌ها».
4. **«راستا» is a line, «جهت» has a sense.** «پروتون‌ها هم‌راستا با میدان» → «گشتاورها هم‌جهت با میدان».
5. **Name the quantity, not its owner.** «پروتون به دور میدان می‌چرخد» → «گشتاور مغناطیسی پروتون به دور راستای میدان می‌چرخد».
6. **A component is not a share.** «۹۸ درصد مغناطش را عرضی می‌کند» → «مغناطش عرضی ۹۸ درصد مقدار آن در تشدید است».
7. **One word, one meaning in the chapter** (here جفت، سخت، پوشش، تصویر). «اسپین‌هایی که جفت نشده‌اند» → «اسپین‌هایی که با یکدیگر برهم‌کنش ندارند».
8. **«از … می‌آید» hides the relation.** «ولتاژ از تغییر شار می‌آید» → «ولتاژ برابر است با آهنگ تغییر شار».
9. **Instruments and pulses do not feel, break or pay.** «پالس اختلاف ۷ هرتز را حس نمی‌کند» → «اختلاف ۷ هرتز در برابر بسامد رابی ناچیز است».
10. **A heading or definition names its subject and its kind.** «عدد هادی» → «مدت پالس ۹۰ درجه»؛ «تشدید یعنی میدانی که …» → «تشدید هنگامی رخ می‌دهد که …».

### Habits of teaching from the student review

- Repeat: one concrete question on the first page, answered with a number; a person with a reasonable wrong argument (first
  where it is right, then where it stops); counting before formalism; «نقشه راه» and «وارسی» around a derivation; a third
  self-test question that is really new.
- Never: a fact that the main text needs, inside an optional box; «به دست می‌آید» over a step that is not shown; results of a
  later chapter as a list of proportionalities; a decision without how it is carried out; a guess whose answer stands just
  above it; one symbol with two meanings without a warning.
- In print no ledger ids, no file names of the project, no notes on how a source was read. The data section names each
  assumption in words; the id stands in `outline/plans/chNN-ledger.yml`.
- A method or a definition covers all its cases, or says which case it is. A simple picture is called a picture.
- Coupling: spins «برهم‌کنش»; coils and circuits «کوپلاژ»; pairing «جفت شدن».

### Tools

- `pdf_to_png.py` takes a file prefix (`folder/p`), not a folder. `draft_iso.py` can take over 120 s when several writers
  render: give it a timeout of 400 s.
- No Persian words inside `\text{…}` beside a formula: the order becomes confusing. Put the words into the sentence.
- A number with a sign stands in `$…$`, also in a table cell and in prose: `$-45$` درجه. Outside a formula the sign prints
  on the wrong side («1750-»). `lint_chapter.py` reports it.

### More recurring faults (reviews of Ch 2)

1. **«برابر» beside a symbol means "times" or "equals".** «وتر آن $\lvert w\rvert$ برابر $\lvert z\rvert$ است» → «طول وتر برابر است با حاصل‌ضرب $\lvert w\rvert$ در $\lvert z\rvert$». With a number («۱۳۴ برابر ولتاژ کل») it is safe.
2. **«نما» is the exponent, not the power.** «انتگرال هر نمای $z$» → «انتگرال $z^n$»؛ «نمای یک‌چهارم بگیرید» → «ریشه چهارم بگیرید».
3. **«بردارهای برابر» have the same direction too.** For equal length: «بردارهای هم‌اندازه».
4. **«دو برابر کردن بسامد» changes the frequency.** For the strength: «دامنه جمله‌های با بسامد مثبت دو برابر می‌شود».
5. **«هادی» is a person and a conductor.** Beside coil, wire or resistance write «سیم‌پیچ گیرنده» or «سیم‌پیچی که هادی ساخت», never «سیم‌پیچ هادی»; the conductor is «رسانا» in the whole book.
6. **A comparative cannot carry a fraction.** «نصف بلندتر» → «ارتفاع آن نصف می‌شود».
7. **Signed Latin numbers in table cells go into `$…$`;** otherwise the sign prints on the right («63+»).
- pgfplots loses precision in differences such as `sqrt(1+x^2)-1`: write plot data from the program. Wide formulas in a
  table overlap without a report: look at every table.

### More recurring faults (review of Ch 1)

1. **«یکنواخت» only for "the same everywhere"** (glossary: homogeneity). Growth: «با آهنگ ثابت»، «به صورت خطی».
2. **«میدان محوری» is ambiguous.** «میدان روی محور» (place) or «مؤلفه محوری» (component).
3. **A point beside the axis has no "distance from the centre" equal to $z$.** Write «فاصله از صفحه سیم‌پیچ» and «فاصله از محور».
4. **First words that are read as another phrase:** «به جای حسگر» (instead of), «به سرعت دست» (quickly), «از جمله‌هایی که» (among others), «جریان کلی» (general). Rebuild the sentence.
5. **«با $1/r$ کم می‌شود»** → «با $1/r$ متناسب است».
6. **A table header names the quantity of the column** (rate, error), not the point or the method alone.
7. **«با هم صفر می‌شوند»** → «جمع آن‌ها صفر است».
8. **A slash with two factors below it needs brackets:** `$k/(3z^2)$`.
9. **A person at the first appearance in a chapter gets the profession:** «هادی، مهندس الکترونیک گروه، …»; never the name directly before «سیم‌پیچ».

### More recurring faults (review of Ch 7)

1. **A field does not «می‌گردد».** Closed field lines are not a field that rotates in time. «میدان به دور سیم می‌گردد» → «خط‌های میدان دایره‌هایی به دور سیم‌اند». Keep «چرخان» for $B_1$.
2. **«کاری ندارد» means "is easy".** For zero work: «کار میدان صفر است». Always say whose work it is; «کار می‌خواهد» is work done by us.
3. **«مؤلفه عمود بر سیم میدان» is a broken chain.** → «مؤلفه‌ای از میدان که بر سیم عمود است».
4. **«دیگر» and «بار دیگر» have two readings.** «در یک دور دیگر صفر نیست» → «روی مسیر بسته، دیگر صفر نیست»; in a text about charge, «بار» for "time" is a trap.
5. **«در ۲۰ سانتی‌متری مرکز» has no direction.** Say along which axis; for a pair of currents say whether they have the same direction.
6. **«در فاصله‌ای برابر با شعاع» does not say whose distance.** → «اگر فاصله دو حلقه برابر شعاع آن‌ها باشد».

### Traps of the tools (Ch 12)

- An asterisk in a title is written `\*` (`$T_2^*$` in a chapter title breaks the label otherwise).
- A range with a Latin unit in a table header goes into `[50–64 mT]{.ltr}`.
- A plot line outside the axis range shrinks the whole figure: clip it or end it inside.
- A glossary term with a symbol is written without dollar signs («ضریب b»).
- Curves for figures: `from bookdata import write_csv` (`write_csv("chNN-name.csv", ("x", "y"), rows)`); it leaves an unchanged file
  alone, so figures do not look outdated after each run.
- Number and unit stand together inside the math: `$x=10\ \text{ppm}$`, never `$x=10$ ppm`. A range in a table cell: «۵ تا ۱۰».

### More recurring faults (review of Ch 12)

1. **«کند» after a noun is read as the verb.** «اثر میدان‌های موضعی کند» → «میدان‌هایی که آهسته تغییر می‌کنند». «حرکت کند» as a fixed name beside «حرکت سریع» is safe.
2. **A foreign name that is a Persian word** (Carr = «کار») gets its first name.
3. **«تا یک‌پنجم کم می‌شود»** can mean "by" or "to" → «به یک‌پنجم … می‌رسد».
4. **«ثابت» of a field: in time or in space?** → «با زمان تغییر نمی‌کند»؛ «در همه نقطه‌ها یکسان است».
5. **Average of times or of rates?** With exchange or several processes the rates $1/T$ are averaged or added; write «آهنگ».
6. **A comparison must share the feature that the lesson teaches.** Constant different rhythms illustrate $T_2'$, not $T_2$. Say where the comparison stops.
7. **«مربع» beside a drawing** reads as the shape → write $(\ldots)^2$.

### More recurring faults (review of Ch 22)

1. **«بار» as a unit of pressure** reads as "times" («۳۶ بار»). Write pascals and a comparison with «فشار جو».
2. **«خطوط میدان» are field lines.** For equal strength: «خط ۰٫۵ میلی‌تسلا»، «خط‌های هم‌اندازه میدان».
3. **«سیم دو برابر ضخیم‌تر»**: thickness or area? «سیمی با سطح مقطع دو برابر».
4. **«از حد … می‌گذرد»** can mean "meets" or "exceeds". Say «کمتر از حد … است».
5. **«درون سیم‌پیچ»** is the bore or the winding. «در تونل»؛ «در سطح مقطع سیم‌پیچ»؛ «روی سطح داخلی سیم‌پیچ».
6. **Step numbers used twice** («گام نخست» in a figure and in a list). Name the step by what it does.
- A `/` inside an item of a TikZ `\foreach` list splits the item: put it in braces.
- From the review of Ch 3: «مستقل از …» means "independent of …" (vectors: «مستقل خطی»); «سر» of a tube, coil or magnet is its END (beside it: «دو طرف», «کنار»); a number «تغییر می‌کند», it does not «جابه‌جا می‌شود»; «هر ماتریس دو راستای عمود را …» is not «دو راستای عمود وجود دارد که …»; «اندازه سیم‌پیچ» is its size («اندازه حساسیت» for a modulus); a matrix is «بدحالت», not its answer; no «نه» before any noun («نه درس نخست» → «۹ درس نخست»).
- From the review of Ch 3, content: do not divide a LARGEST error by √N (only the usual error of independent readings falls so); say which kind of error a table shows. The calibration of the scene must be more accurate than the claimed result. A best parameter found by knowing the true answer is not available to the people in the scene; do not print the true answer before the scene reveals it. Do each new operation once with numbers before the general formula.
- From the review of Ch 4: in a chapter with sampling «نمونه» is only the sample of the signal (specimen: «جسم», «ماده», «لوله»); «عکس» is photograph, opposite and converse: write which; «به جای» before a place reads "instead of" («به محل»); an equality with «درصد» outside the formula is false (`$8/\pi^2=81$ درصد` → «$0.81$، یعنی ۸۱ درصد»); the mean of |s|² over a period is «توان میانگین», not «انرژی»; «کوتاه» is not «با مدت محدود».
- From the review of Ch 4, content: a clue in the story must exclude the other explanations (a narrow line alone proved nothing); ask what a sensible engineer would try first, and let the scene try it or say why it cannot; a sufficient condition is not a necessary one; when a text says "this same filter / coil / program", the test must use the same one.
- From the review of Ch 5: a temperature RISE is not a temperature («دمای پایای ۴۰ کلوین» → «افزایش دما»); «گام» for the time step only, in chapters with numerical methods («مرحله» for a stage of an argument); «X یعنی Y نیست» reads "X means: not Y" → «X به معنای Y نیست»; the program gives a number, not the sensor; a person's name directly after a quantity makes it theirs («نتیجه برنامه زهره»); «سیم‌پیچ هادی» is read as "conductor coil": name the coil («سیم‌پیچ گرادیان»).
- From the review of Ch 5, content: a design choice names the goal it serves, and the text checks it against the purpose stated in the first sentence of the scene; a limit is rounded to the safe side; an answer meets its own requirement after rounding; a table must pass the test that the text asks the reader to do (print enough decimals); refer to lessons by label, not by count.
- From the review of Ch 8, language: «فاصله» is a length, a difference of values is «اختلاف»; «تنها» after a noun reads "only"; a noun straight after «در مرکز», «هسته», «معادله» joins it by ezafe («هسته آن دیواره»): change the order; «گویی» as the first word reads "as if" → «یک گوی»; «ثابت‌های زمانی», not «ثابت زمانی‌ها»; a list of things to check is written with «آیا».
- From the review of Ch 8, content: a cited paper that only USES a value (input of a simulation) is no source for it: cite the measurement; a caption must be true for every case it names; the answer to the opening question is worked out on the page, not the easier sister case; before a decision, ask what else stands in the real machine behind the modelled part.
- From the review of Ch 9: an adjective makes a fixed term («حالت پایه» = ground state, «حالت ویژه» = eigenstate, «تصویر برداری» = imaging): rebuild the phrase; the mean of lengths is not the length of the mean («طول بردار میانگین»); «X برابر مقدار بیشینه است», not «به اندازه X بیشینه است»; a formula straight after a noun becomes its value; a positive or negative result needs «جهت», not «راستا»; ask of every heading and key idea: result, probability or mean? A key idea keeps its condition. A quantity named in the opening question («بیشترین سیگنال») is defined there.
- From the expert review of Ch 9: a formula taken from the clinical machine is tested at 50 mT before it is printed for both (weak coupling, high-field and large-signal limits can fail there); "exactly three quarters of the spins" and "each spin with probability three quarters" are different ensembles; a clinical rule says what a MISSING sign does and does not prove.
- From the review of Ch 6, language: «مانند X … نمی‌کند» reads "like X, it does not" → «برخلاف X»; «برای همین» before a noun reads "therefore"; «پس زمینه» reads "background" → «بنابراین زمینه»; «به روشنی ۳۲» reads "clearly"; «به درستی … نمی‌شوند» negates "correctly"; «در فاصله σ» is "at", within is «کمتر از σ اختلاف دارد»; «فقط روش X خطای کوچکی دارد» reads "only X has an error"; signed differences from a mean are «انحراف»; "noise of 10 units": say once that it is the standard deviation, and write «واریانس» where squares are added.
- From the review of Ch 6, content: a rule that the chapter teaches is obeyed by the chapter (threshold after seeing the data); data used to pose a question are not used again to answer it; simulated story data: tell ALL conditions of the choice of the seed; an experiment is designed for the question of the scene, not for the formula of the lesson; a probability is printed with the assumptions it depends on, tested by changing them; a result that was not proved is not its opposite; a ratio to the true value is not the error.
- From the review of Ch 10, language: heat is taken FROM a body that is cooled (say who gives and who takes); an energy evaporates litres, it is not evaporated; «بیشتر از آن است که» reads as a comparison → «دلیل اصلی این است که»; «حدود» is "about", limits are «حد پایین» and «حد بالا»; «توان» of a cooler: electrical or «توان سرمایشی»; the ratio of two minimum values is no minimum ratio; if a lesson forbids a phrase, define its short form at once or never use it again.
- From the review of Ch 10, content: a "physical limit" is a limit only without the simplifying assumption of the model (one temperature for all metal): ask whether the method that the text recommends breaks it; an extrapolated exponential is tested against measured values; an acceptance test names the state of the object (loaded, empty, warm, cold); compare an assumed value with measurements from more than one maker; an allowable stress is not the yield strength; a hint in the scene ("there is an error here") is redeemed.
- From the review of Ch 13 (so far): a row of pictures is read from the RIGHT in Persian; a caption that says «شکل اول و سوم» or lists names in left-to-right order points at the wrong pictures: put the name under each picture and refer to it by name; exponents become 0, the exponentials become 1; an area under a gradient is «میلی‌تسلا بر متر ضرب در میلی‌ثانیه», because «در میلی‌ثانیه» reads "per millisecond"; if a puzzle is solved by a measurement, print the measured value.
- From the language review of Ch 13: «جمع می‌کنیم» only for a sum (factors: «حاصل‌ضرب»); an indefinite «-ی» after «این + noun» makes a false adjective («این پالس فازی می‌سازد»); «هر ۶۴ …» is "every 64", the whole set «همه ۶۴»; "ahead / behind" beside a signed table: give the sense of rotation; an echo is an instant, not a place («در چه لحظه‌ای»); a percentage of remaining signal names its reference (after the excitation, or at the start of the readout).
- From the review of Ch 13, content: the plainest sentence of a subject is the one that gets forgotten ("the data are not an image"): ask what a newcomer believes wrongly and say the opposite; "at least" needs a proof that nothing shorter exists, also with the tricks of the same chapter; data copied by symmetry carry copied noise; a time constant of the whole object is not that of a pixel; if real machines avoid the limit found in a lesson, say how before the answer, not eight lines after it; a comparison of two machines names every input that differs.
- From the review of Ch 20, language: a comparative of strictness needs its direction («سخت‌گیرانه‌تر»: larger or smaller?); a limit says whether it is one-sided or peak to peak, also in the key idea; «هر خط در میان» is every SECOND line → «از هر خط به خط بعد»; «به‌سختی برقرار است» reads "does not hold"; «پاسخ هادی:» is Hadi's answer, not the answer to Hadi; «آهنربای بسته» is the cylinder, the circuit is «مدار بسته»; «آسانسور بالا» reads "upper lift"; «سطر» for a line of a table or sheet where «خط» is a line of a drawing or of $k$-space.
- From the review of Ch 20, content: a safety sentence prints the dimension it depends on (height of the storey) and is tested for unfavourable values and in all directions; what the text says "is written in the sheet" stands in the final table; a neglected constraint that raises both values gives no lower bound for a percentage; a mean and a median from one source are not put side by side without a word; a limit from an assumed gradient carries that gradient with it; "no solution" names its conditions; explain what a program may change and what is fixed before its result is used.
- From the review of Ch 32, language: «سود» is an increase, a ratio is «… برابر می‌شود»; the exponent is «نما», «توان» is watts or the whole power; a state is not named like a machine («روی میز» = unloaded beside «دستگاه رومیزی»); «جنس» is the material, not thickness; «دور بیشتر» reads "farther" → «افزایش تعداد دور»; «گذشته» is "past" → «گذرنده»; a number after a label word becomes an index («سیگنال ۲»); both sides of an equality have the same unit; people have the name and the job of `outline/story.md`; the 3 T machine of the group exists on paper: measurements at 3 T are made on the scanner of a hospital.
- From the review of Ch 32, content: a limit formula names the geometry it was derived for (loop ON the surface) and is not "confirmed" by a number that agrees by chance; a finding that rests on one assumed value (Q of the capacitor) is printed with that value and tested over its range; a statement shown at one size (copper hardly matters, 5 cm) is tested at the size that the answer recommends; compare a model with ALL published points, not the best one; before an antisymmetric image is explained by a product, check whether the product is symmetric.
- Web edition: a formula in the running text longer than about 40 characters makes the page wider than a phone: set it as a displayed equation.

## Recurring faults after chapter 15

- «حالت عادی» is read "normally": «حالت کاری عادی». «مجاز» is a verdict: name the assumption it rests on, also in the bridge and the summary.
- «هیچ بیماری» can be read "no illness": «هیچ‌کس». «به اندازه X افت» is BY X, «به X می‌رسد» is TO X.
- «اندازه تصویر» is its size, «تصویر اندازه» is the magnitude image. In a grey image write «روشن»/«تاریک», not «پررنگ»/«کم‌رنگ».
- In a chapter with a head, «سر» is only the head: «لبه»، «انتها»، «پیاپی». «سطر کوتاه»: in time or in k? Write «مدت سطر» or «گستره سطر».
- The answer to a guess box is calculated for exactly the case that was asked, and has a test.
- An assumed value that decides the chapter's answer needs a source and a small table of what other values give.
- Nerve limit: effective radius of a whole-body coil 0.34 m (chapter 15), never 0.20. A table and a figure with the same columns run in the same direction.

## Recurring faults after chapters 14, 21 and 25

Language:
- «از حد/معیار می‌گذرد» means "exceeds" and "passes the test": «بیشتر است از»، «معیار را برآورده می‌کند/نمی‌کند». «دلخواه» is "arbitrary"; the wanted value is «مطلوب».
- An adjective of the tool is not given to its object: «پالس بازکانونی» refocuses, «مغناطش بازکانونی‌شده» is refocused.
- «رسانایی / ابررسانایی» with the indefinite «-ی» are the names of a quantity and a phenomenon: «ماده‌ای که»، «سیمی که». A resistance times area is not «در هر سانتی‌متر مربع».
- «باید N برابر افزود» is N+1: «باید N برابر شود». «ایمن» for a design is a promise: name the risk that becomes smaller.
- «ایستادن» of a machine is also "to stand": the event «از کار افتادن», the state «خاموش». «سر» of a wire: «انتها». «تخلیه» is venting and evacuation. «محتاطانه» only if every other assumption makes the result better.
- Cold is not a quantity: say who takes heat from whom. In a steady state nothing "stays" and terms do not "become equal": read the equation aloud term by term.
- Finish the sentence before a displayed formula; a verb after it gets lost. A title «X بدون A و B» denies B too.
- A share or percentage names its whole, also in key ideas («گرمای تسمه‌ها», not «گرمای جرم سرد»).

Content:
- A named cause is tested by changing it ALONE (chapters 14 and 25: the named cause gave another number than the one printed).
- A requirement is checked for every member and every direction (straps that only pull: how many pull?).
- The scene states every condition on which its surprising numbers depend; a reader who simulates it as written must get them.
- An answer that rests on assumed values is printed with its range, from a table that changes one assumption at a time.
- "Reported less than 10 %" is an upper limit, not a measurement; a maker's figure for transport is not one for operation.
- A self-chosen design criterion keeps its own name; it is never «حد بدن». Compare a new material on equal terms (same amount of copper, same year).

## Recurring faults after chapter 23

- The indefinite «سیم‌پیچی» (a coil) is written like the act of winding: «یک سیم‌پیچ …». «قالب» is only the coil former; a closed vessel for resin is «محفظه». «گروه» is the team of the book; others are «پژوهشگران …».
- A guess question asks for the smallest or the largest value; otherwise several answers are right. It must not be answerable from a neighbouring chapter that already gave the number.
- A safety rule has «باید» or «نباید». «کسی … نمی‌ایستد» describes, it does not warn.
- «گرم» needs its temperature (room, or above the critical temperature). «آهنگ» is a rate in time; with position «به ازای هر میلی‌متر» or «مشتق مکانی». «مقاومت» of a material is «مقاومت کششی» in a chapter with ohms. Current is not named $B_1$: $B_1$ is always the RF field.
- A loss of strain "of 0.05 per cent" is written $5\times10^{-4}$. Printed parts that do not add up to the printed total need a sentence.
- The group does not build the 3 T magnet: a "measurement" on it belongs to «در تمرین گروه».
- Defects that break the group's own limit are not declared harmless because another defect is worse.

## Recurring faults after chapter 16

- The null of a tissue is «زمان عبور از صفر»; «زمان صفر» reads $t=0$. A tissue is not zero, a sequence does not know, a pulse does not save: name the signal or the magnetization.
- No percent sign in a table cell with Latin digits (it prints on the left): the unit goes into the header.
- The «چون» of a key idea is tested against the lesson's own special case. Warnings after «این نام‌ها … نمی‌گویند:» turn round: «به یاد داشته باشید».
- A train has a number of echoes and a duration: two terms. In a chapter with images «روشن» and «سفید» are not free words.
- A chapter that teaches a choice ends with the METHOD in a few steps and one exercise with a new case, not only with one result.
- Tables follow from the printed equation; if a program includes more (a train, a decay), the caption says so. Data the reader needs come before their first use.
- Many names side by side need one table of names and one figure in time.
- «کم‌خطر», «در هر میدانی کار می‌کند» are verdicts: write the measured fact with its condition.

## Recurring faults after chapter 34

- «اجازه نمی‌دهد» of a device reads "prevents". A missing permission: «مجوز … نیست», followed by a sentence with «نباید».
- A rule of thumb with a limit is read backwards as permission below the limit: say what it does not show.
- Check the units of the words, not only of the formula: «نسبت ولتاژ به مقاومت» is a current. One symbol, one definition ($R_{11}$ was body, then body plus wire).
- A "measurement" of the story that comes from the model is called so before the model is compared with it.
- An everyday verb that the opening defines («می‌ارزد» = at least 20 per cent) is not used loosely afterwards.
- A comparison of designs states what is equal (wire, volume, time). «N برابر کم» is not an operation: write the fraction.
- decoupling is «کاهش کوپلاژ», detuning «خارج کردن از تشدید», trap «مدار تله» (never «واهم‌بندی», «دام موازی»).

## Recurring faults after chapter 26

- «می‌چرخد» is a motion in time. A direction that differs from place to place does not turn: give the angle as a function of the place. A multiple needs a quantity («دو برابر زاویه محل», not «دو برابر محل»).
- «برگشتن» is "return" and "be reversed": domains and moments «وارونه می‌شوند». «گشتاور» alone is the magnetic moment; torque is «گشتاور نیرو».
- An error is «تصادفی» or «منظم»; «مشترک» does not say which. State the pattern (same sense everywhere, or following the torque).
- A limit with a distance or a volume is read backwards as "safe below it": say what holds beyond it and for the larger part. A list of safety points says that it is not sufficient.
- «در آزمون ما» for a simulation is wrong: «در شبیه‌سازی». A caption «همه عددها محاسبه‌اند» must not stand over choices and data of a maker.
- "Seen in 45 of 50 patients": say that all 50 had the disease. A curve for one material may not carry the crossing point of another.
- The term is «نفوذپذیری», never «تراوایی». «میدان‌پایین» is an adjective of a device; the field itself is «میدان ضعیف».
- Answers: the number of the first part after a bold heading jumps in print; begin with a word («پاسخ ۱:»).

## Recurring faults after chapter 33

- «وزن» of a channel in a text with patients is body weight: «ضریب کانال». «بیماری …» with the indefinite «-ی» is an illness: «یک بیمار».
- A fault that becomes «ضعیف‌تر» has two directions: name the quantity that rises or falls.
- A test called «نهایی» reads as acceptance: say which property it tests and what it does not show (heat, safety).
- A finding about a vulnerable group (pregnancy, children, implants) names its base («بیشتر» than what) and says that it is no advice.
- A list of dangers says that it is not complete; a distance in it is read as safe beyond it.
- «بار» is electric charge, load and "times"; a capacitance is not a charge. «بلند» of a pulse beside a peak is height: «مدت پالس».
- The 3 T machine is on paper: nobody of the group measures or changes cables on it. «فرض کنید …» or «باید …».
- A diagnosis taught from one symptom (two peaks) must be unique, or the text says what else gives the same symptom.

## Recurring faults after chapter 24

- «هیچ یک به هدف … نمی‌رسد» for an upper limit says the opposite: «از حد بیشتر است». "Near the limit" for a value beyond it hides the result.
- A safety list says that missing signs prove nothing and that the list is not sufficient; it forbids («هیچ‌کس نباید …») and does not describe; it names the patient who cannot walk.
- A warning device that must be "tested" says who tests it and how it must not be tested. The name of an emergency button contains what it switches off.
- A key idea with "when" is tested against every answer of the exercises.
- «تحمل می‌کند» with a duration reads "fails afterwards". «سخت» before a verb reads "violently".
- «نقطه آغاز» of an event is not used for the zero of an axis. «درس پیش» is exactly the lesson before; otherwise a label.
- One word, one meaning in a chapter: «تخلیه» (energy, gas, room), «بخش», «بسته», «کلید», «عادی», «افتادن».

## Recurring faults after chapter 17

- «کمی» is read "a little": «کمّی» with tashdid. «تحریک» is for nerves; magnetization has «برانگیزش». Convolution is «کانولوشن», spins have «برهم‌کنش».
- A word that the chapter defines («تکرارپذیری») is not used in its everyday sense anywhere in the chapter.
- Say whether the VALUE or the ERROR follows the law («$T_1$ گزارش‌شده با $f^2$ متناسب است», not «خطا»).
- A corrected threshold names what is divided. A percentage of false positives names its base: voxels, maps or studies.
- «با $T_1$ از میان می‌رود» reads as a moment: «با ثابت زمانی … واپاشی می‌کند».
- A key idea about a result ("a coloured spot means …") leaves room for the error that the same lesson teaches.
- A limit for a "real change" says for which tissue and which repeat it holds, that it does not name the cause, not better or worse, and that a smaller change is not "no change".
- "Change one thing at a time" holds for our own stories too: a control for time. A model that made the data cannot prove its own correction.
- A study cited as support is read for the DIRECTION of its result.
- A summary table prints equalities. «درجه سلسیوس» for temperature beside flip angles. Two Latin words are never joined by «،» alone.

## Recurring faults after chapter 18

- «دست‌کم» / «حداکثر» with a value that FALLS: "at least a loss of" is «حداکثر» for what remains. Name the quantity, then choose the word.
- «هیچ … نمی‌افزاید», «فقط …» in a chapter on savings read as promises: say which other loss remains.
- A noisy IMAGE of the head is not a damaged head: «تصویر سر», in headings and questions too.
- An omitted thing needs its verb: «نیمی از سطرها» is read as recorded or as left out; «ثبت نکردن», never «نگرفتن».
- A bold "does not depend on X" is tested against the table that varies X.
- A figure above a guess box does not carry the answer in its labels.
- A test value is not used to find the coefficients that predict it.
- A step of k has no thickness, a voxel has. A slice is not moved; its image is shifted.
- «عددهای کمی» after chapter 17: «تعداد کمی …» or «کمّی». «ساختگی» is "faked": simulated is «شبیه‌سازی‌شده».
- How a source was read (abstract only) stands in the data table in three words, never in the running text.

## Recurring faults after chapter 36

- «مجذور میانگین» is the square of the mean; the mean square is «میانگین مجذور». Variances are averaged, not noise values.
- A factor in dB is a ratio of powers, a per cent of SNR a ratio of voltages: say which, and per cent of what. "An x dB amplifier" names no quantity.
- A phase change of whole turns is no change: give the remainder.
- A rounded-up integer does not stand behind «=».
- «دیگر» after a noun and «بیشتر نیست» turn a sentence round («با یک بهره دیگر», «دو بیت بیشتر نیست»).
- A person's or a maker's name never stands directly beside a component («برد هادی», «سازنده ورودی»).
- «عقب‌افتاده» is an insult: «دیرتر», «با تأخیر». A register is «ثبّات», with tashdid.
- Where decibels carry an argument, a small table in the natural unit (volts, steps) stands before the formula.

## Recurring faults after chapter 27

- An object that the opening calls "not yet built" is not measured, tuned or warmed later: «فرض کنید …», «در شبیه‌سازی», «روی کاغذ».
- "Which error decides?" and "which error hurts most if it grows?" are two questions: print the result without any error beside the table that worsens them one at a time.
- An upper limit: «کمتر از حد است», never «به حد می‌رسد». A share of simulated cases is a count («۱۷ از ۲۰»); 20 of 20 is not «مطمئن».
- «درجه سلسیوس» for temperature, «درجه» for angle, «توان دوم» for a polynomial. A number directly before a noun counts it.
- «همکاری» with the indefinite «-ی» is cooperation: «یکی از همکاران». «سهمی» is a parabola and a share.
- A warning box names the danger in its heading and forbids («نباید»); it does not only describe. It is not split over two pages.
- «غیرفعال» means "without current": define once, never as a predicate of a magnet or an iron piece.
- A key idea with «فقط» is tested against the self-test questions below it.

## Recurring faults after chapter 29

- «کناری» is "adjacent" and "at the edge": «مجاور» or «آخرین». «پیوسته» is "without interruption" and "spread over a surface": one meaning in a chapter.
- «کوتاه آوردن / کوتاه آمدن» of an error or a requirement turns the meaning round: «خطای بزرگ‌تری را پذیرفت».
- A caption that ranks causes is tested against the bars above it and says which equal change is compared.
- A pair of bare numbers («۴۵ و ۲۰۰») is not a name for a requirement.
- "The field of X lies along $B_0$" is said of one COMPONENT; «اندازه» forgets the sign. A field that vanishes on the axis is not zero beside it.
- A model without organs does not say what happens in the shoulders. A percentage of an average threshold protects no individual; «مجاز» does not stand in the title of an example.
- The step that leads to the most important number of a lesson stands on the page: a reader with a pencil must reach it.

## Recurring faults after chapter 35

- «از آستانه گذشتن» for a value BELOW a threshold ("gets past it"): say «کمتر از آستانه است و قطع خودکار عمل نمی‌کند».
- "The slowest step decides" beside a sum of the steps: say which steps follow each other and which overlap.
- A power names four things at first use: peak or mean, where (amplifier or coil), one port or both, and what a percentage is of.
- A diode is «روشن» or «خاموش»; «باز» and «بسته» of diodes, traps and switches are read both ways.
- The last answer repeats the conditions of the lesson (with patient, calculated, lossless) and uses the FINAL design: if the design changed on the way, every number that hangs on it is calculated again.
- A key number of an earlier chapter keeps its term («بازده فرستادن», not «عدد سیم‌پیچ»). «بار» is charge, load and "times": «بار الکتریکی» at the first use.
- "Protection acts within the time that the maker tested" is no promise that the part survives. A safety box that forbids only the untrained reads as permission for all others.
- Blanking is «قطع بهره», a protective trip «قطع خودکار», peak power «توان قله».

## Recurring faults after chapter 44

- «X نیست» after a list of things left out of a model is read as an identity: «در نظر گرفته نشده است».
- «به جای نمونه» for "on the position of the sample" means "instead of": «به محل نمونه».
- «اندازه» is magnitude and size: in chapters with images «تصویر اندازه» and «ابعاد». «روشنایی» is the pixel value, «سیگنال» what the object gives.
- «برمی‌داریم» for "take" means "remove"; «سطحی» for "of area" means "superficial".
- "Independent of the position" is tested at the two extreme positions; "the cause is …" is tested by calculating how much of the effect that cause explains.
- "This is what the person in the scene saw" is tested against exactly what the scene says the person did.
- «شبکه» always takes an adjective: منظم, ریز, عصبی, رایانه‌ای. Gridding is «نگاشت به شبکه».
- No Persian word inside `\text{}` of a displayed formula beside numbers (it prints on the wrong side).
- The opening question must not contain the answer of one half of the chapter.

## Recurring faults after chapter 19

- A self-test or answer is checked against the PRINTED listing or table, not against the figure or the program.
- "The program checked it" is read as permission: say against which numbers, who typed them, and that it is no permission to play the file on a machine.
- An element of a model does not carry the bare name of the real thing in a key idea («اسپین محاسباتی»).
- A test for a wrong model names the sequence for which it holds; a rule ("no common divisor") is tested against the examples printed below it.
- Tubes or curves named after tissues: say once what is in them.
- An example command must not contain the answer of the task. A chapter with programs says how to install what it needs and what happens without it.
- A shortened name («باقی‌مانده», «گام», «پرونده») has one meaning in the chapter. «بسته» is package and closed. "Closed page" is no translation of "from memory".
- If the final answer differs from a formula, the reader is told which assumption of the formula fails.

## Recurring faults after chapter 38

- «برش N میلی‌متری» is the THICKNESS. A position is «برش در N میلی‌متری مرکز».
- «همه» + singular («همه سطر») reads as a plural: «کل سطر». «سطر» is a line of the image, «ردیف» one of a table.
- "Independent layers" that act through one common line are not independent: say what they share.
- «زمان مجاز» reads as a time that may be used: «خطای زمانی مجاز». A limit for random errors does not judge a steady drift.
- A symbol of a frequency is not called an angle. A delay is added for one purpose and subtracted for another: say which instant is calculated.
- In a chapter with «قطع», «قطعی» is not used for "certain" or "deterministic" («با زمان‌بندی معین»). «باز» and «بسته» of a stop line are read both ways.
- A reference (@sec-…) is not followed directly by a digit: in print the two numbers meet.
- A worked example uses ALL terms of the rule above it.
- Terms of volume 5: table in `outline/plans/ch38-review-language.md`, section "Terms settled for volume 5" (گام ساعت، پالس شروع، زمان پاسخ، دیرکرد، تأخیر، مدت پیش‌اندازی، مهلت، همگام، خالی شدن بافر، فرمان دوحالتی، زنجیره توقف، حالت امن).

## Recurring faults after chapter 31

- A remedy for the MACHINE (a slower ramp) in the same paragraph as the limit of the PERSON is read as the safe value for people: print what the body model gives for the remedy too.
- Text below a figure gives values for the same current, field or setting as the figure.
- A current "is" no energy, a voltage "stores" nothing. «خالی کردن» of a capacitor only when it is empty; a discharge time is followed at once by "this is no waiting time".
- «در» for "door" beside a noun reads "in".
- Before you coin a word for a part of a pulse, take the word of chapter 15: «بالاروی»، «بخش ثابت»، «پایین‌روی»، «سطح» (never «بخش تخت»، «خیز»، «مساحت»).
- A key idea of the form "small … is worse than large …" is tested against every row of the table above it.
- Printed sums close with the printed digits, or the text says that the digits are rounded.

## Recurring faults after chapter 30

- An adjective of the SOUND given to the sequence: «قطار بلندتر» reads "longer train". Name the sound.
- "Fewer reversals" is a count; if the count is equal it is a rate: «در هر ثانیه».
- A heating time from cold is not a permitted time: give starting temperature, layer and limit, and the time from the working temperature.
- A duty ratio per axis holds for one axis alone: say so in the caption.
- One column of a table has one quantity and one unit (kV and kV/mm never below each other). A key idea about a threshold is tested against EVERY row of the table.
- A ratio of displacements is not compared with a ratio of speeds.
- An answer that hangs on a coincidence closer than the error of its model must say so in the lesson and in the answer.

## Recurring faults after chapter 28

- The effect of a part on a peak-to-peak value is not the peak-to-peak value of the part: say which one answers the question.
- «گذشتن از» a check means passing it or skipping it: «وارسی خطایی نشان نداد».
- A comparison word (آینه، ترازو، جعبه، صفحه) serves one object only in a chapter.
- "Independent route": say what the two routes share (data, geometry, material curve).
- A value just above a limit fails, and the same test holds for every option of a studio.
- If a worse setting gives the better number, say that two errors cancelled.
- No line break between number and unit: no-break space.

## Recurring faults after chapter 37

- A superlative of temperature («داغ‌ترین») for the place of the largest POWER: name the quantity.
- «بدون شرط» of a device reads "unconditionally safe": name the label (MR Safe, MR Conditional «دارای شرط MR»).
- «در حدشان نگه دارید» = keep AT the limit: «نباید از حد بیشتر شود».
- A time to reach damage or a dose ("after 5 minutes", "one hour") is read as time allowed: the next sentence says that it is not.
- A question "may we ...?" about people is answered with «نه» first, then with the calculation.
- A small number for the whole-body mean never stands beside the worst place without its name.
- A fallback decision must not rest on the model whose failure triggers it.
- «همیشه … نمی‌…» can mean "never": «گاهی … نمی‌…».

## Recurring faults after chapter 39

- A clock: «لبه» is the instant, «گام» the interval.
- After a term is defined, the human picture that introduced it (hesitates, decides, news) does not return in headings, key ideas, captions or the summary.
- «بازی کردن» for "play a table" is no Persian: «شبیه‌سازی کردن»، «اجرا کردن»; say whether board or simulation.
- The summary does not promise more than the lesson.
- A count or an instant read from a program is printed with its zero, and the printed code gives the same number.
- «کی» is "who" and "when": «چه زمانی». «ساعت» beside a clock is not an hour.
- «تا پایان ۲۰۲۶ در دسترس است» is a deadline: «در دسامبر ۲۰۲۶ در دسترس بود».

## Print fault found in chapter 43

- A code span of several digit groups (`28 00`) is printed in reversed order inside Persian text and no check notices it. Write $\mathtt{28\ 00}$, or put it in a code block.

## Recurring faults after chapter 41

- "Repeats everything" in a scene is a statement: the solution must still hold when the reader takes it literally. A message quoted in the opening is taken up again in the answer.
- «نه A درست است و نه B» after a warning asserts that both are false: «به این معنا نیست که …».
- A calibration value is defined together with the pulse, load or setting for which it holds.
- Waiting time and time to completion are two numbers: guess box and answer use the same one.
- «برنامه», «پاسخ» and «حالت» need an owner: whose program, answer to what, state of what.
- Name a table column; «ستون راست» and «ستون اول» are ambiguous in print.
- «هر چند» in a header is "although"; «سهمی از» is "a share of"; «پس زمینه» is "background".
- A key on a screen and an emergency stop never share the bare word «توقف» without one sentence that separates them.

## Recurring faults after chapter 43

- Where left and right are the subject, captions name the pictures instead of «راست» and «چپ»; compare every caption with the printed page.
- «سر» is head, end and "on": with a patient or phantom only the head.
- A direction that can be reversed is «جهت», never «راستا».
- "Delete after …" is an instruction to delete: write «پیش از … نباید پاک کرد».
- A list of places to clean, check or protect says that it is not complete.
- «سطح» of a gradient is its area; its strength is «اندازه».
- Hexadecimal digits: say so once. «بایت کم‌ارزش», not «بایت کوچک».
- A design task prints every condition that its checker tests, and a key to the names in its form; a sound design outside the assumed convention must not be refused.
- `@sec-…، ۶٫۲` is reversed in print also with a comma between: put a Persian word between them.
- When a label is wrong, say also what happens to results that were already sent.

## Recurring faults after chapter 40

- An adjustment that creates an error does not "correct" it: say what was right before.
- A test that hid a fault did not come out «درست»: «مطابق انتظار».
- An integer is «عدد صحیح»; «عدد درست» is a correct number.
- «واقعی» and «سنجیده» never stand in the description of a calculation.
- The person in the story follows the safety order that the chapter teaches, also in the happy end; a failed safety test is followed by "do not connect", not by a work-around.
- «کنسولی که آزمون را بگذراند نباید …» forbids only those that pass: «هیچ …، حتی اگر …».
- The state of a repository or product: past tense with its date, never «اکنون» or «هنوز».
- The value printed on a part (attenuator, generator) is given with the condition for which it holds.

## Recurring faults after chapter 45

- A person's name after a body part or an image of a body («رگ مریم», «برش مریم») makes it that person's body.
- "Rows from top to bottom" is read as image rows: name the direction in $k_y$.
- «درمان» for the correction of a machine error, and «پالس قلب» for a start pulse, are read medically.
- A chapter that asks "what is real?" defines the word and uses it for nothing else.
- A visible detail of a figure that the text does not explain is taken for a new finding.
- «N برابر بیشتر طول می‌کشد» is N+1: «N برابر می‌شود».
- The term is «کدگذاری فازی», not «کدگذاری فاز».

## Recurring faults after chapter 62

- «رد شدن» means pass, be rejected and exceed: «معیار را برآورده می‌کند / نمی‌کند».
- «شرط» is a requirement; "condition" as a state is «وضعیت».
- Statistical independence is «مستقل»; circuits without a shared part are «جدا»; «نامربوط» is irrelevant.
- "Minimal" is not "smallest".
- A word of the opening question is defined by what it means, not by the lamp that shows it.
- "N times better" beside an upper limit: give the fraction of the limit.
- A rule for how to bypass a protection is read as permission to do so.
- A statement about a probability after n clean trials names its confidence.
- Terms of safety (volume 9, chapter 70): the table in `outline/plans/ch62-review-language.md` is binding.

## Recurring faults after chapter 50

- A force in newtons is not «فشار»: «نیرو», «پیش‌بار», «نیروی تماس».
- A value calculated with data from another specimen is neither «واقعی» nor «اندازه‌گیری‌شده»: say whose data, and that the result is calculated.
- "The material is lighter" is said of the part: density of the material, mass of the part.
- A change of diameter is not the gap on one side.
- «معیار انتخاب» chooses, «حد پذیرش» accepts or rejects; not one word for both.
- «سرد» of a metal process is at room temperature; in a chapter with a cryostat say so.
- Stiffness is «سختی», hardness always «سختی سطح»; Young modulus «مدول یانگ»; deflection «خیز»; a maker's sheet «برگه داده»; «آلومینیوم», «تیتانیوم». Table for volume 7: `outline/plans/ch50-review-language.md`.

## Recurring faults after chapter 52

- The answer lists the evidence: every clue it uses must have been given in the scene in the same words.
- A lesson on safety must not open with the use that it forbids.
- A key idea that joins two mechanisms (magnetic and electric shielding) gives each its own condition.
- "R is larger at low, L at high frequency" compares ohms with henries: name $\omega L$ («راکتانس»).
- An act that is a fault in one lesson and a remedy in another needs one sentence that separates them.
- "The next lesson calculates it": open the next lesson and look.
- «حتماً» in a question about insulation or safety is a guarantee.
- A formula with a stated range is not used outside it in its own table (0.2 mm copper at 2 MHz with the thin-wall formula).
- A comparison with a published measurement says WHAT it tests; agreement in a simple case does not confirm the hard one.

## Recurring faults after chapter 54

- In a chapter with doors, «در» before or after a noun reads "in", and «در اثر» "because of": choose another order.
- «فاصله» in decibels beside a sender reads as its distance: «N دسی‌بل بیشتر از».
- A rule for wires, printed after a paragraph on the body, applies to the body: say that it does not.
- A reason in a safety table is read as an order of actions.
- A relation sign directly after a Persian word prints reversed: both sides stand in the formula.
- Noise «در ۲۰ کیلوهرتز» reads as the frequency: «در پهنای باند ۲۰ کیلوهرتز».
- Every number in decibels says of what (power, field, level) and against what.

## Recurring faults after chapter 46

- A ratio quoted from the program must follow from the printed columns; if an offset was subtracted, print it.
- "The setting that lowers X also lowers Y" is tested on every neighbouring pair of rows.
- A table "one assumption changed at a time" needs the row with nothing changed, for the same object.
- A residual printed as a number says whether it is a difference or a (relative) sum of squares.
- "Seen" by the limit of a program is not "seen" by a reader.
- Zero of N: print the upper limit and its confidence.
- A lesson called by its count («درس پنجم») does not match the printed number: use the label.
- A story whose data are simulated and selected says both in the opening.
- Terms for 46 to 48: the table in `outline/plans/ch46-review-language.md` is binding.

## Recurring faults after chapter 53

- "The strong board does not break" in an answer about something that carries a person is a promise: name the calculated quantity.
- A remedy called «راه کوتاه‌تر» sounds better, not weaker.
- The artefact is in the image, never in the person («عیب در کودکان»).
- A factor («۱۵ برابر») names the quantity, the starting design and the goal.
- A clue that only motivates the design is not a clue that the answer explains: test every clue of the scene against the model, with direction and frequency.
- The amplitude of a motion and the amplitude of its difference between two moments are two quantities.
- «تکیه‌گاه» carries a beam or board, «پایه» is the stand or foot of a machine; «تخت» is the whole table, «تخته» its board; «انتها» (not «سر») is the end of a beam.

## Recurring faults after chapter 51

- A story set that was constrained (total forced to be right) is not "a little better than usual": say what was forced.
- A tolerance (full width) and a limit (plus/minus, half) differ by two: every rule "one tenth of" says of which.
- An advantage that shrinks does not «می‌رسد به»: "only 11 per cent is left", and of what.
- A step that measures or tries a part asks what the part is: a strong magnet does not go near steel instruments.
- One requirement of one part has one value in the whole chapter.
- A cause named by one lesson must survive the other lessons (a shrink factor applied to the same part).
- 3D printing is «چاپ سه‌بعدی», «چاپگر», «چاپی».

## Recurring faults after chapter 63

- The object of an accident has the name used in the news and in the other chapters: «کپسول», not «بطری».
- «باردار» is "pregnant": a membrane or a capacitor is never «باردار» in a chapter about patients.
- A remark that an emergency device is too slow says when it must still be used.
- A time "until it arrives" says which point of the body arrives.
- A key idea keeps the condition that the text around it has just shown to be decisive.
- A real death is mentioned only if it is the same case as the one discussed.
- A ratio of risks is never given without the base risk.

## Recurring faults after chapter 64

- A calculation with a dangerous case is written with «در محاسبه فرض می‌کنیم», never as an order («بزنید», «بگذارید»).
- A wrong practice described with «می‌کنند» reads as accepted practice: say in the same paragraph that it is not.
- An answer claims a place only when a clue has excluded the other places.
- "All tests were good" is checked against the test that found the fault.
- A weak live part is never called "not a great danger": say what it is a sign of.
- «پاره» is for insulation or cloth; a conductor is «قطع».

## Recurring faults after chapter 42

- «زاویه پالس» is the flip angle; the direction of B1 is «فاز پالس». A chapter with both never writes «زاویه» alone.
- A key idea "X is not in the file" is tested against the columns printed above it.
- "Independent" for a second program: name what both share in the same sentence, also in the answer and the summary.
- "Each assumed the other's rule" says the opposite of "each assumed that the other uses his rule".
- A rule that an earlier chapter already printed is recalled, not discovered again.
- "Shown on the bench" for a simulated bench is false, also in the happy end.
- A quantity in mT/m is a gradient, never «میدان».

## Recurring faults after chapter 65

- «کمبود X به N درصد رسید»: the quantity that falls is X, not its lack.
- «نیمه‌گرفته», «نیمه‌باز» name 50 per cent as soon as the chapter has numbers.
- «هیچ‌گاه» in a table of a model is a promise: «تا … ثانیه نرسید».
- A person's wrong and dangerous sentence is never called "partly right" before it is said which part is wrong.
- "Everybody" in an order to leave names those who cannot leave by themselves (patient in the bore, child).
- In a summary with several "N seconds before", each time stands behind its own place.
- A final decision lists the same signs as the warning box of the chapter.
- A cause proposed for a hidden fault must have been possible under the premise of the story.
- «احتمالی ندارد» means "is improbable": write that the probability is not given.
- A figure and the calculation show the same geometry (direction of a jet, wall of a sensor).

## Recurring faults after chapter 48

- A quantity that grows with time (age, wait) needs a name for each instant at which it is read; the same column title in two tables means the same instant.
- A measured ratio is repeated with a slightly changed size before its cause is named; sizes that are powers of two are special cases.
- A control measurement must be long enough that the call of the function does not decide it.
- «می‌کند» for a protection that the program does not have: say «باید» and say that ours lacks it.
- «همیشه» in a question needs the number of trials in the answer.
- The parts named in a key idea are counted against the bars of the figure above it.
- "Processor" in a comparison says how many threads were used.
- The heading of the answer names the object that was tested, not the wish of the first page.

## Recurring faults after chapter 55

- "Turn it until the reading is largest" is an order to put a hand where the pulse is: say that the pulse is off while something is moved.
- A chapter that teaches "change only the claimed cause" must do so for its own culprit too.
- A key idea on a test is applied to the numbers of the opening scene before it is printed.
- «محل» for a frequency reads as a place in the machine.
- "One degree warmer for half an hour" is a step or a ramp: say which.
- A table of faults must not contain the answer of the chapter with its exact number.
- «به تنهایی» after an act: "only this object" or "this act is enough"?
- A rule for the best order is checked under exactly the conditions of the example (here: the last suspect needs no test).

## Recurring faults after chapter 57

- «خطا نمی‌دهد» of an instrument reads "makes no error": «هشدار نمی‌دهد».
- «اتصال کوتاه» is only a short circuit; a short lead is «اتصال کوتاه‌تر» with its length or inductance.
- "Both are right" needs two names for two quantities; the opening must not define the quantity once for both.
- A demand is fulfilled or not for the purpose for which it was written, never for another one.
- «تمرین» with a person and an instrument reads as practice at the bench: «مسئله‌ای روی کاغذ».
- «بار سیم‌پیچ» (loading) is not «بار الکتریکی»: «اثر جسم بر سیم‌پیچ».
- A prediction written "before looking" shows where its number comes from.
- "100 equal images": the settings are equal, not the images.

## Recurring faults after chapter 66

- A sign in a table of first actions carries ALL conditions of the act: «پاسخ نمی‌دهد» is not yet «نفس عادی ندارد».
- "Any doubt about a life is enough" is true for one danger only: name the danger that the button ends.
- «تمرین کوئنچ», «تمرین آتش» read as producing the event: «تمرین کارهایی که هنگام … باید انجام شود».
- An order to lock a door says who has checked that nobody is inside; a person posted as a guard gets a safe place and the condition on which that person leaves too.
- "Nothing shortens it" after a button: say "after the button was pressed".
- «چه زمانی می‌توان وارد شد؟» with a calculated number is a permission: ask before which time it is impossible.
- "No loss" of a delay in a network is no loss in the END TIME, not for the person who waits.
- A studio that asks for the worst failure compares all failures of the chosen option.
- A force taken from another chapter comes with its sign (attraction or repulsion): read the program output, not only the size.
- "Both guides say": check each guide for each sentence.
- A share that follows from an assumed spread (36 %) is not a result; print what other spreads give and state what survives.

## Recurring faults after chapter 58

- «حتماً دیده نمی‌شود» reads "certainly not": «کافی نیست», «ممکن است دیده نشود».
- In a chapter on tests a PART does not «شکست می‌خورد» and is not «رد می‌شود»; the test does not accept it.
- A key idea of the kind "the better quantity lowers both errors" is tested against every row of the table at the same limit.
- «آموزش @sec-…» makes reading a chapter a training. «هنگام پالس دست نزنید» allows it between two pulses.
- A sheet is tried out by reading it, never by handing a device to a person who does not know it.
- "Cold" and "warm" belong to the part that changes its temperature, not to the instrument beside it.
- The map figure is part of the text: it must not name the answer of the opening puzzle.
- A root of squares is a size, not a probability; a sum of limits guarantees only if it is at most the demand.
- An instrument misses a fault because it shares the CAUSE, not because it sits inside the box.

## Recurring faults after chapter 67

- "Recover hours" is not «ساعت برمی‌گرداند»: name the quantity and say «کم می‌کند».
- If the opening asks for ONE change, count what the winner contains: what else must be bought, stored or written for it?
- A baseline that nobody would choose is called an assumption, and the simplest improvement is printed beside the winner.
- Digits directly after a Latin letter («A: ۲۲۲۷») change places in print, also in figures: put a Persian word between them.
- An uncertainty is not a largest error; if one is doubled in a decision, the other is too.
- A measurement is credited only with the faults that change its result.
- «فقط X باید …» states a duty of X. A prohibition is «هیچ‌کس نباید … مگر …».
- "With the mains off" is never the condition for hands in a cabinet with a capacitor bank.
- «نگه‌داری» is maintenance; to store is «انبار کردن», «ذخیره کردن».
- An opening question about a clock time («چه زمانی؟») gets a clock time.
- "No data found" is written only after a search in the open literature of the subject itself, and names where one looked.

## Recurring faults after chapter 73

- A scanner with a superconducting magnet is never «خاموش» when a person lies in it: no pictures are being taken, the field is on, the person was screened.
- The person in a scene says "I changed only one thing" while the picture shows which: the puzzle is over.
- A ratio quoted for a picture is checked in the picture: noise changes it.
- A mark on a map is said of the map, not of the person: never "came out of the scanner with a red region".
- A rule tested with one quantity ($T_{1\rho}$) and used for another ($T_2^*$) says so.
- «تا N میلی‌متری X می‌رسد» can mean "comes as near as": «تا فاصله N میلی‌متر از X گسترش دارد».
- Specimens from donors are named as such at the first number, not only in the data section.
- «یک نفس», «آرام», «معاینه», «مچ» have a second meaning in a chapter with patients.
- An image improvement near an implant (lower field) is followed by "this does not make the implant safe".
- A value taken from a table of another chapter is read with its column head (field); two values of 73 were shifted by one column.

## Recurring faults after chapter 56

- A process temperature is checked against the limit of EVERY part in the oven, not only of the glue.
- A lesson that teaches a general idea with the running case must not use the cause that a later lesson finds.
- If every session left its own test piece, its value is read, not estimated from the share of the others.
- The question asks about the OTHER objects: the count in the answer must not include the first one.
- A thing that nobody opened is not «سالم»: "does not contain this cause".
- A hypothesis marked as one in its lesson stays one in the summary, in the figures and in their captions.
- "Needs tools and an experienced supervisor" reads as a list of conditions for doing it: begin with the prohibition.
- A standard whose text was not opened is described only by what its public page says; no "the standard asks".
- Two objects that carry the argument do not get names that differ only by dots (ب/پ).
- A model answer uses only the data given: look up each of its input numbers in the tables above it.
- A load on a joint is force AND torque: compute both before "a hundred times stronger than needed".

## Recurring faults after chapter 59

- A decision in the last lesson is tested against the rule printed in the opening, word for word. If the rule accepts the wrong object, say «پذیرش نادرست», not "not accepted".
- After "both were right", take the full sentence of each person, not only its true half.
- Praise of the loser («برای کار دیگری بهتر است») is checked against every column of the final table.
- The opening must not carry out the test that its bold question asks for.
- In a forced choice, right answers are not "seen" objects: subtract the guesses.
- A dramatic failure of a model is shown with its setting: say at which settings the method does NOT fail.
- A value better than the data allow is a warning, not a merit: say what the limit of the data is.
- "All numbers of this chapter are calculated" is false as soon as one published limit is quoted: «همه عددهای این داستان».
- A relation sign beside a Persian word in a table cell prints reversed: write «حداکثر», «دست‌کم».
- «از حد گذشتن» is both "pass" and "exceed": never use it for a test.
- A formula in a table cell cannot break: give its column enough dashes or print «@eq-…» in the cell; order «کمیت | رابطه | شرط».
- Two numbers of a study are compared only if they have the same comparison partner (same reduced data, or full data).

## Recurring faults after chapter 68

- A count in the opening says what is counted under which name; a later scene must not write the same event under another name.
- "Rate at an age" is failures in an interval over the time worked IN that interval, not over the time of the parts that got there.
- A key idea found on one case (constant rate: zero gain) is tested on the other cases of the chapter (falling rate: loss).
- Count the questions in a decision figure; «هیچ‌کدام» is not a question.
- A time calculated from a full tank is not used beside a tank that the story has at 70 per cent.
- A column "failures in the N days after" needs the failures that would have happened anyway.
- «شکل ۴» for a parameter is Figure 4: «پارامتر شکل».
- A warning that forbids an act "in order to …" allows it for every other purpose.
- "Nobody may work on a live cabinet except trained people" permits live work: the prohibition names the cabinet, not its state.
- «هر دو سال» is "both years" and "every two years": «هر ۲۴ ماه».

## Recurring faults after chapter 47

- If a test is repeated with another object, ALL its counts are printed again, not only those that change little.
- "Without seeing the object": check that no table of the answer used the true object.
- A failed experiment does not show that conditions are necessary; it shows that they are not sufficient only if they were fulfilled.
- A check of the program with a toy problem is not a check of the method on pictures.
- "Nothing was selected" is said only if place, size, training set and noise were all not selected.
- «نمونه» in a chapter on samples is never an example or a random picture; «نمونه‌برداری کامل» is a complete measurement.
- A key idea "every layer/step does X" is tested on the last one.
- Headings inside a detective story are read as the answer: read all headings alone, in order.
- A ratio of squares is not «N برابر نوفه».
- An answer cites only counts that a table prints.

## Recurring faults after chapter 74

- "Bright means ill" is denied so that it reads "bright means not ill": a denied equation needs both sides («نه نشانه بیماری است و نه نشانه سلامت»).
- A figure or table that compares options in an early lesson contains the winner of the last one: look at every option printed before the answer.
- A rule printed in the first lesson names the same objects that the final table counts.
- «هر دو X» is "both X"; "any two X" is «هر جفت از …».
- A change below the limit of repeatability is neither an effect nor "only noise".
- "Not seen in the image" is never written as "did not have".
- A self-test question that removes a series, a test or a drug names the model, not a patient.
- A low predictive value is followed by "a positive result still has to be followed up".
- A share of a volume (partial volume) is checked against what the geometry allows.
- Only the four people of `outline/story.md` have names, with exactly their professions there.

## Recurring faults after chapter 69

- One reading has no trend: a value is «خوانش», what is recorded is «کمیت».
- The count of parts in a scene (which module is the first?) is checked against the program that makes the figure.
- The date of a limit is not the date of the failure: name which one, also in headings and self-tests.
- A limit has one rule in text, glossary and neighbouring chapter: reaching it starts the work.
- The answer claims for each link of a chain only what the table of evidence says of that link.
- "No effect was seen" keeps its upper limit in the answer; compare that limit with the whole before you call it small.
- A difference of two uncertain numbers has the uncertainty of both; successive readings are rarely independent: say what correlation does.
- The axis of the first figure is not counted from the culprit; a heading must not answer the guess box under it.
- If our calculation from a paper differs from the value the paper prints, both stand in the same paragraph, with the ways in which both can be right.
- The physics of a failure is checked for size: would this temperature really burn this part?
- An alarm rule of a study is quoted with its repetitions (3 in a row, 4 of 5), not as a rate per examination.

## Print faults found by the writer of chapter 75

- A Persian title in `refs.bib` prints with reversed letters: give the English title of the document.
- A citation in a narrow table column overflows: put it below the table.
- Latin text directly before a citation prints in swapped order: put a Persian word between them.

## Recurring faults after chapter 60

- «عوض شدن» of an object is replacement («تعویض»); a changed object «تغییر کرده است».
- The bold question must not assert what its own list of answers leaves open: say what was SEEN to change.
- A person in the story predicts with the estimate of the group, never with the value hidden in the program.
- If limits are written in standard deviations, less scatter does not reduce false alarms.
- Rows of a table are not quantities: count what is really recorded, and use the rule that the group really uses.
- "The deviations cancel" is true of a mean, not of a sum.
- A second simulated case with the same people and the same days is announced as separate data.
- From day 34 to day 42 are 8 days and 9 readings: say which is counted.
- An interval in an answer carries its share of cases and its assumptions (known baseline, size of the change, independence).
- A series chosen for teaching is called chosen where the reader first sees its result, with what a typical one shows.
- A test that begins by unplugging can repair the contact: a difference near zero does not clear the part.
- A good image number does not make a suspect receive coil safe: cable or connector suspected means no person until it is checked.

## Recurring faults after chapter 70

- "Most of the time" for the most frequent of many: 6 of 20 is not «بیشتر وقت‌ها».
- A key idea of the kind "normal answer: look before this point" is tested on the failure of the opening scene.
- A probability never permits an act on hardware; the safety rule does.
- "Send nobody in" also names the person who already lies in the machine: getting that person out comes first.
- A table of tests is read against the list of forbidden repeats of the same chapter (spark, heat, smell).
- "It was not intermittent" after two trials is compared with the lesson that calculates how many trials are needed.
- The numbers of a general example must not be those of two suspects of the story.
- A share between listed suspects is printed with «اگر علت یکی از این‌ها باشد».
- A fault after the place where data are stored cannot change the stored data: check every row of a prediction table against the order of the chain.
- A suspect is one failure MODE of a part; excluding the mode does not exclude the part.
- The chance of n good results if the repair did nothing is not the chance that the fault is still there.
- A story number changed to make the wanted answer win is told to the reader together with the value at which the order flips.
- A time "to the last suspect" is not the time to the confirmed or repaired part: say which one is meant.

## Recurring faults after chapter 75

- A general word for "permission" is false as soon as one of the countries has none: name the act (letter, certificate, declaration, licence).
- «هر یک از X آگاه شود» is "each of them"; "any one of them" is «حتی یکی از X».
- A rule read in ONE country and used elsewhere out of caution keeps both halves in the key idea.
- The people of the running project never sell, install or repair for patients: change to an invented maker in the bridge sentence.
- Before a national regulation is described as in force, search for a later edition and for its repeal; print edition, date and where it was read.
- A list of ways "two remain" is checked for a third, and the third is followed by whether it fits our machine.
- If the chapter promises an answer for two regions, each verdict gives both.
- The answer table takes each fact from the card itself, not from a second statement in a later lesson.
- Advice to change a sentence so that a rule no longer applies also says that the deed must change.
- Two probabilities are compared over the same length of time.
- Year of receipt of a report is not the year of the event.
- «برنامه» is software, plan and our script: one of the three in a chapter, the others get another word.
- "Similar to our machine" beside a device on the market is followed by what this similarity does not prove.

### Print faults found by the writers of chapters 70 and 71

- Persian digits directly after `@sec-…`, `@tbl-…`, `@fig-…`, `@eq-…` (also after «،») print in the wrong order: put a word between («برابر», «مقدار», «حدود»).
- `\text{word: }` directly before a number inside a formula prints in the wrong order: put the word outside the formula.
- English titles in `refs.bib` need double braces, otherwise capitals are lost.
- The log of failures and repairs has one name in the whole book: «دفتر تعمیر».

## Recurring faults after chapter 61

- If a lesson shows that a result does not support a claim, every table that prints this result with this claim is read again, also the opening.
- The answer lesson says why the second most likely candidate is NOT the answer.
- The example of the lesson just before the answer uses neither the quantity of the answer nor a number near it.
- An indefinite «-ی» on a person can make the name of the activity («ممیزی»): write «یک ممیز».
- «آزمون» and «آزمایش» need one sentence of difference where both occur.
- "The number was right" of a reading: the reading was valid, the true value is another number.
- «با خود برد» of an installation says "transferred", not "lost".
- A belief is called false only for the case the chapter refuted (repeating the SAME test, not more tests).
- "Evidence belongs to the machine" names the version and the settings too.
- A chapter uses a result of a LATER chapter only with its meaning told.
- A requirement met exactly may still miss the need: tell how often the change is seen at the limit.

## Recurring faults after chapter 76

- «هر دو برابر شدن» is read "both becoming equal": «هر بار که … دو برابر شود».
- "N things need a price of X" gives the price of all together: «قیمت هر دستگاه».
- «چه می‌شود؟ هیچ» is read "it becomes zero": «تغییر نمی‌کند».
- A definition ("paid once") is tested on EVERY row of the table below it.
- One word for profit, interest and advantage («سود»): name which.
- A person is credited at the end only with the sentence that the opening prints.
- The same event (six months of delay) has the same cost in every lesson, or the text says what was left out.
- A final rule of the group is run through the chapter's own calendar: is the money there on that day?
- A quotient that is exactly a whole number has no margin: look at what one unit more would give.
- A sensitivity figure uses equal ranges, or says that the ranges differ.
- «گیرنده» for a person who receives something is the receiver of the scanner in this book.

## Recurring faults after chapter 71

- A question that asks what would have PREVENTED something and also by how much it becomes shorter contradicts itself.
- The narrator does not state what the last lesson refutes ("there is nothing else in the log"): say what the person FOUND.
- «اتصالی» is a short circuit in everyday Persian: «یک اتصال», «تماس بد دوشاخه».
- "The machine does not work without its protection" is a wish, not a fact: write the prohibition.
- An act forbidden "for the purpose of ..." is allowed for every other purpose: condition first, then "never".
- "Compared with the bad day" shows a change, never that the repair worked.
- A numbered item that the answer cites is looked up in the list.
- A risk calculated for one source is not printed as the risk of everything.
- A dot in a table of tests is compared with the shares a later figure gives to the same test.
- An example called complete has every field filled: "the version is written" is not a version.
- «سطر», «ردیف», «خانه»: line of a text, row of a table, field of a form.
- Waiting hours by the calendar and working hours are added only with a sentence that says so.

## Recurring faults after chapter 49

- "Only one thing changed" in the opening also denies the change the bold question asks about: say in WHAT only one thing changed (the method).
- A heading "less X, more Y" names the quantity: less scatter of the pixels is not less scatter of the result.
- A limit for pairs without change is not "a difference that is real with 95 percent".
- An experiment planned with the limit EQUAL to the wanted change finds it only half of the time: test every answer "how many scans?" against this.
- Two trained networks are compared only if number of training pictures and of steps is equal, or the difference is printed.
- A bar of plus and minus L is 2L wide: the caption says "on each side".
- A caption "the less X, the more Y" is tested on EVERY point of the figure.
- A true value printed early must not equal the reported number by chance without a sentence.
- "The eye agrees" is not written about an outline that was simulated.
- An assumption table of a studio does not contradict the result of the lessons, or says that it does.
- «پس از N درصد، …» is read "after N percent": «بنابراین از این N درصد …».
- A formula derived for an ideal decision is checked on the program actually used before it is called the cause.

## Recurring faults after chapter 72

- «اغلب», «معمولاً» and «بیشتر» beside a printed probability below 50 per cent: compare each with its number.
- "Only if A" written where the text proved "if A".
- The low end of one interval compared with the MIDDLE of another.
- A side story changes a datum of the main puzzle (delivery time, money): say whether it holds there.
- A term defined as a state and then given in hours.
- Advice of a lesson that the final answer does not follow: say why.
- The summary table prints the loss under the question "what is saved?".
- A field or value below a limit is not a permission.
- A figure of two ways needs every branch whose probability the text uses.

## Recurring faults after chapter 77

- «بیمار از دست رفت» = the patient died. A missed diagnosis: «تشخیص داده نشد».
- What the group can test is not called the evidence that is missing for somebody else's product.
- An invented number never stands beside a real count of a real product without «فرض کنید».
- A rule with two conditions says what happens if only one is met.
- Agreement with a model in one small study is «سازگار است», not «همین دیده شد».
- A warning box on the first page must not contain the answer.
- The words of the claim itself get a verdict, not only a better sentence beside it.
