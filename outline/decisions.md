# The author's decisions

Record each answer **word for word, with its date**. Read this file at the start of every session.

## 0. The request (2026-12-24)

> "I need to re-write this book so that it reads more like a science book. I developed a better workflow
> (J:\Claude\Farsi_Book_Workflow) over the course of other simillar works that would help here as well, specially
> J:\Claude\Farsi_Book_Workflow\FARSI-SCIENCE-BOOK-WORKFLOW.md. Please update any info that is inaccurate in this
> book as well. I want you to continue until the work is completly done"

Rows marked **(coordinator)** below are defaults chosen by the coordinator so that the work need not stop. The author
has not confirmed them and may change any of them.

## 1. The book

| Question | Decision | From |
|---|---|---|
| Reader | Has just finished high school, motivated; led step by step to a real MRI engineer | author's preface (`index.qmd`) |
| After the book | Can derive the physics, design each subsystem, build and test a low-field scanner, and knows what a clinical machine needs | author's preface |
| Depth | Every equation is built, derived and explained | workflow file, section 3 |
| Honesty | The preface keeps: work in progress, the author is not a subject expert, AI tools were used, verify before any design, clinical or safety decision | author's preface |
| Must not contain | A claim that a design here is safe or approved for people; diagnosis advice; step-by-step live work on energised, cryogenic or magnet hardware as if training were not needed | (coordinator) |
| Pilot | Chapter 11. The full loop, then sent to the author. **The writing does not wait for the answer**: "continue until the work is completly done". The author's remarks are applied to all chapters when they come | request of 2026-12-24 |
| Commits | None without the author's word: a push to `main` publishes the site | (coordinator) |

## 2. Language

| Question | Decision | From |
|---|---|---|
| Ezafe | No mark: «فصل اول», «هسته پرتوزا», «زاویه چرخش», never «فصلِ», «هستهٔ» | author, workflow file, section 4 |
| Digits | Persian in prose; Latin in math, code and `{.ltr}` | workflow file |
| Register | «ببینید»، «حساب کنیم» | workflow file |
| Cast | Four people, `outline/story.md` | author kept a cast in the other book; names (coordinator) |

### Competing words, settled 2026-12-24 (coordinator; counts in the first draft)

| Concept | Write | Not | Why |
|---|---|---|---|
| frequency | بسامد | فرکانس (1294) | glossary |
| precession | حرکت تقدیمی؛ «حرکت تقدیمی دارد» | تقدیم alone, پیش‌نشست (0 uses) | تقدیم alone means "offering" |
| noise | نوفه | نویز | glossary |
| flip angle | زاویه چرخش | زاویه پرتاب، زاویه تلنگر | three names for one thing |
| convolution | کانولوشن | پیچش | پیچش also means winding and torsion, both in this book |
| k-space | فضای $k$ | فضای‑کی | |
| radiofrequency | رادیوفرکانس، RF | رادیوبسامد | a scripted «فرکانس» to «بسامد» makes this non-word: never replace blindly |
| firmware | سفت‌افزار | میان‌افزار (80) | **error in the first draft**: میان‌افزار is middleware |
| magnet | آهنربا | آهن‌ربا، مگنت | |
| magnet bore | تونل آهنربا | بور، سوراخ | بور is boron and Bohr |
| cryocooler | سردساز | کرایوکولر | |
| coil | سیم‌پیچ | کویل | |
| relaxation | واهلش | آسایش | glossary |
| magnetization | مغناطش | | |
| diffusion (MRI) | دیفیوژن | پخش | پخش is also broadcast and spread |
| maintenance | نگه‌داری | نگهداری | |
| finite element method | روش اجزای محدود | المان محدود | |
| patient table | تخت بیمار | میز | |
| artifact | آرتیفکت | | |
| resonance | تشدید | رزونانس | |
| period | دوره | پریود | |
| uncertainty | عدم قطعیت | | |
| receive array | آرایه گیرنده | | |

## 3. Later decisions

| Date | Decision | What had to follow |
|---|---|---|

## Settled 2026-12-24, after the reviews of Ch 2 and Ch 11

- Electrical conductor: «رسانا», never «هادی» (that is a person in the story). «سیم‌پیچ گیرنده», never «سیم‌پیچ هادی».
- «خارج از تشدید» (off resonance), «بیش‌قطبش» (hyperpolarization), «موج مرجع» for the wave and «بسامد مرجع» for its frequency.
- Coupling: spins «برهم‌کنش»; coils and circuits «کوپلاژ»; «جفت شدن» only for pairing.
- «توان» $z^n$, «نما» $n$. «جهت» has a sense, «راستا» is a line.
- $Q$: at the first quality factor of a chapter that also has the receiver channel $Q$, one sentence says that they are different.
- «القاوری» (inductance), «سیملوله» (solenoid), «نفوذپذیری» (permeability), «گذردهی» (permittivity), «گردش» (circulation):
  never اندوکتانس, سولنوئید, تراوایی.

- Terms (2026-12-24): concomitant field = «میدان همراه» (never هم‌راه, هم‌نگهبان, هم‌زمان, میدان ماکسول); flux linkage = «شار پیوندی»; spherical harmonics = «هارمونیک‌های کروی»; magnetic monopole = «تک‌قطبی مغناطیسی».
- echo = «اکو» in every compound (زمان اکو, اکوی اسپینی, اکوی گرادیانی), never «پژواک» (2026-12-24).
- peak-to-peak = «قله‌به‌قله»; mid-plane = «صفحه میانی»; warm bore = «تونل گرم»; coil former = «قالب سیم‌پیچ»; temperature margin = «حاشیه دمایی»; passive shielding = «پوشش غیرفعال» («عایق», never «پوشش», for the insulation of a wire) (2026-12-24).
- Terms (2026-12-24, after Ch 3): ill-conditioned = «بدحالت», ill-posed = «بدوضع»; matrix exponential = «نمایی ماتریس»; orthogonal projection = «تصویر قائم»; linearly independent = «مستقل خطی» (errors: «مستقل»); harmonic = «هارمونیک» everywhere, also in a Fourier series. Title of Ch 3: «جبر خطی: ماتریس، تجزیه ویژه و SVD».
- Terms (2026-12-24, after Ch 4): aliasing = «آلیاسینگ» everywhere (never الایاسینگ, آلایش, هم‌پوشانی), «تاخوردگی تصویر» only for the result seen in an image; overshoot = «فراجهش»; decimation = «کاهش نرخ»; transfer function = «تابع تبدیل»; carrier frequency = «بسامد حامل».
- Terms (2026-12-24, after Ch 5): conductivity = «رسانندگی» (electrical and thermal), conductance = «رسانایی» (never for σ); initial condition = «شرط آغازین»; mode = «مد»; damper = «میراگر»; underdamped / overdamped = «کم‌میرا» / «بیش‌میرا»; settling time = «زمان نشست»; thermal diffusivity = «ضریب دیفیوژن گرما»; von Neumann = «فون‌نویمان».
- Terms (after Ch 8): «پوشش فعال» = the method (active shielding), «سیم‌پیچ پوششی» = the coil; thermal shield = «سپر گرمایی».
- Terms (after Ch 9): coherence = «همدوسی», incoherence = «ناهمدوسی» (never «انسجام»); stationary state = «حالت مانا» («حالت پایا» is steady state); probability amplitude = «دامنه احتمال»; the formalism word in the text is «ماتریس چگالی».
- Terms (after the draft of Ch 6): estimate / estimator = «برآورد» / «برآوردگر» («تخمین» only for a rough everyday guess); statistical bias = «اریبی», unbiased «بدون اریبی». Title of Ch 6: «احتمال، نوفه و برآورد».
- Terms (after the draft of Ch 10): thermal = «گرمایی» in every term: «نوفه گرمایی», «رسانندگی گرمایی», «سپر گرمایی», «انقباض گرمایی»; never «حرارتی».
- Term: gradient moment = «گشتاور گرادیان» («لحظه» is an instant of time).
- After the reviews of Ch 10: RRR = resistivity at 273 K over that near 4 K, in the whole book; «جرم سرد» is an object; stage of a cryocooler or amplifier «طبقه» («مرحله» = step); energy level «تراز», not «پله»; «بهره» only gain; cooling power «توان سرمایشی»; limits «حد پایین» / «حد بالا» (not «حدود»).
- After the language review of Ch 13: EPI = «تصویربرداری اکوپلنار» (not «اکو-مسطح»); readout = «خوانش»; reversal of the readout gradient at the end of a line = «برگشت» («چرخش» is rotation of magnetization); ghost «شبح»; geometric distortion «اعوجاج هندسی»; area of a gradient in $\mathrm{mT\,ms/m}$, never «در میلی‌ثانیه»; the signal «با ثابت زمانی … افت می‌کند», it does not «دوام دارد».

## After the consistency review of volume 1 (2026-12-24)

- Copper at 20 °C: 1.724e-8 ohm m = 5.80e7 S/m [@nbs1966copper].
- Δf is only the signed offset f0 − f_ref; bandwidth is B in noise formulas, with a warning at first use.
- Thermal conductivity is k from Ch 10 on (Ch 5 keeps κ). Loop radius R in field formulas; a where the loop also has a resistance, and the text says so.
- Words: عمق پوستی، فیلتر (not صافی)، هلمهولتس، طیف‌نگاری، ریشه دوم (not جذر)، نگه‌دارنده، یکای سطح.
- «قسمت در میلیون» in prose for deviations, [ppm] in tables and where many such values stand; «میلیونیم» only for a plain fraction.
- Table captions end with a full stop. A caption with two pictures begins with «راست:».
- «درس تکمیلی: » stands in the title of every supplementary lesson. Answers have the form of Ch 1 to 8.
- A term is bold with its English name once in the book; later chapters repeat the meaning with a reference, without the English name.
- The chapters are not in the order of building; Ch 1 says so. Ch 7 plays before the bench machine existed.
- «سیم‌پیچ‌های انتهایی» for the end coils of the main magnet (not «سیم‌پیچ‌های دو سر»); the persistent-current switch is «کلید جریان پایا», the mode «حالت پایدار بسته».
- decoupling is «کاهش کوپلاژ» (never «واهم‌بندی», which looks like the opposite of earthing/bonding), detuning «خارج کردن از تشدید», trap «مدار تله».
- Volume 8: the two ratios of a series of images are «نسبت سیگنال به نوفه تصویر» (over the pixels of one image) and «نسبت سیگنال به نوسان زمانی» (one pixel over the images; tSNR in papers). The term table of `ch57-review-language.md` is binding for 58 to 61.
- Studio heading: «استودیوی طراحی جلد <ordinal>: …» in every volume (not «کارگاه طراحی»).

## Two editions (author, 2026-12-24)

- Both versions are kept and published: the earlier edition (git commit 148cc44, copy in `_first_draft/`) and this rewrite.
- The rewrite is marketed as a **companion** to the earlier edition.
- One landing page on GitHub/GitLab Pages leads to both web versions. Each edition has its own PDF, EPUB, Kindle and other
  store files, with its own title line, cover, file names and book identifier.
- Order: first finish, build and test the rewrite; then the edition work. Nothing is pushed without the author's word.
- Plan: the earlier edition becomes a self-contained project (own theme, tools, figures, references) so that work on the
  rewrite cannot change it; old web addresses of its chapters keep working through redirects.
- Done 2026-12-24 (title and green cover approved by the author): title of the rewrite «ساخت دستگاه پیشرفته MRI: کتاب همراه», subtitle
  «آموزش گام‌به‌گام با مسئله، مثال حل‌شده و برنامه»; green cover (author, 2026-12-24; first book: blue); a fixed `identifier` for each
  book in its `_quarto.yml` and for each volume in `tools/build_volume.py`: never change them.
- `editions/first/` is the project of the first book. Its chapters are not edited; `index.qmd` has a warning box that sends the
  reader to the companion for corrected values, and the foreword of the companion says the same.
- Site: `site/index.html` + `tools/build_site.py` → `first/`, `companion/`, redirects from the old root addresses.
- First book, layout fault corrected 2026-12-24: the foreword was counted as chapter 1, so all printed chapter numbers were one too
  high in web, PDF and EPUB. `editions/first/index.qmd` now starts with an unnumbered heading. Chapter texts untouched.
- `tools/fix_epub.py` percent-encodes < and > in links (old Wiley DOIs), otherwise epubcheck reports RSC-020.
- **One Windows app with both books** (author, 2026-12-26: "both books should be included in the same app"), as a UWP app without
  `runFullTrust`; settings `app/app.yml`. It replaces the two apps of the next entry.
- Windows app of each book for the Microsoft Store (author, 2026-12-24): taken from `J:/Claude/Farsi_Book_Workflow`; settings
  `app/companion.yml`, `app/first.yml`; guide `docs/WINDOWS-APP.md`. Never change `exe` or `identity_name` after publishing, and do not
  rename section labels: readers' notes hang on them.
- Volumes and releases (author, 2026-12-26): both books are also published as eleven volumes, and the volume number stands on
  every volume: cover (`cover/volume.tex` prints it on the approved cover), title, opening page. Both books get the same set of
  files with `tools/build_release.py`. Volume identifiers come from `ident` in `tools/build_volume.py`: never change them.
  Both websites are on GitHub Pages and GitLab Pages, with all files: both publish the committed `_site/`
  and render nothing (author, 2026-12-26).
- Kindle formulas (2026-12-26): short formulas written as text stand in `<span dir="ltr">`, otherwise a reader shows 1/(1-Y)
  as (Y-1)/1. The fix is in `tools/build_kindle_epub.py` of both books; a Kindle file older than it must be rebuilt.
