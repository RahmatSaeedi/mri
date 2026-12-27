# ساختِ کتاب: زنجیرهٔ ابزار، گردشِ کار و تله‌ها

*[English](BUILD.md)*

این راهنما یک **رایانهٔ کاملاً تازه** را به جایی می‌رساند که همهٔ نسخه‌های کتاب را بسازد و
بتواند در مخزن commit کند. همهٔ آن در ۲۳ آبان ۱۴۰۵ (2026-11-13) با یک اجرای «اتاقِ تمیز» روی
ویندوز راستی‌آزمایی شد: کلونِ تازه، TinyTeXِ تازه، محیطِ پایتونِ تازه، و جاوا و epubcheckِ
دانلودشده از اینترنت، و سپس ساختِ کلِ کتاب از صفر.

---

## ۱. شروعِ سریع (ویندوز)

```powershell
# ۱. گیت، سپس مخزن
winget install Git.Git            # سپس یک پنجرهٔ PowerShellِ تازه باز کنید
git clone https://github.com/RahmatSaeedi/mri.git
cd mri

# ۲. همهٔ ابزارهای لازم (اجرای دوباره بی‌خطر است و هر چه نصب باشد را رد می‌کند)
powershell -ExecutionPolicy Bypass -File tools\setup_windows.ps1 `
    -GitName "Your Name" -GitEmail "you@example.com" -WithKindlePreviewer

# ۳. در یک پنجرهٔ PowerShellِ تازه (تا تغییرِ PATH اعمال شود)
python tools\check_env.py         # همهٔ سطرها باید OK باشند
python tools\build_all.py         # همه‌چیز را در _book\ می‌سازد (در آزمونِ اتاقِ تمیز ۷۰ دقیقه)

# ۴. commitِ تغییراتِ منبع و سایت آماده _site/ (خروجی‌های دیگر در گیت نادیده گرفته می‌شوند)
git status
git add -A
git commit -m "Describe the change"
git push
```

`-WithKindlePreviewer` اختیاری است (بررسیِ تبدیلِ خودِ آمازون، بخشِ ۵)؛ جفتِ
`-GitName/-GitEmail` فقط یک بار در هر رایانه لازم است. لینوکس و مک: بخشِ ۳٫۳.

---

## ۲. خروجی‌های ساخت

همه‌چیز در `_book/` قرار می‌گیرد که گیت آن را نادیده می‌گیرد.

| فایل در `_book/` | چیست | کجا می‌رود |
|---|---|---|
| `index.html` و `chapters/`، `site_libs/`، … | وب‌سایت | GitHub Pages (پوشه `_site/` در مخزن است و CI در هر push به `main` منتشرش می‌کند) |
| `ساخت-دستگاه-پیشرفتهٔ-MRI--از-دبیرستان-تا-مهندسی.pdf` | نسخهٔ PDF/چاپی (حدودِ ۲٬۹۰۰ صفحه) | خوانندگان، چاپ |
| `ساخت-دستگاه-پیشرفتهٔ-MRI--از-دبیرستان-تا-مهندسی.epub` | EPUB 3 با معادله‌های MathML و شکل‌های برداری | **Apple Books**، Google Play Books، Kobo، … |
| `MRI-kindle.epub` | نسخهٔ کیندل (معادله به متن/PNG، شکل به PNG، کدِ شکسته‌شونده) | **فقط Amazon KDP** |
| `MRI-kindle-cover.jpg` / `.tif` | جلدِ تبلیغاتیِ کیندل، ۱۷۸۱×۲۵۶۰ پیکسل، ۳۰۰ DPI، sRGB | بارگذاریِ جلد در KDP |
| `kindle-preview/MRI-kindle_epub.kpf` | تبدیلِ Kindle Previewer (فقط با `--kindle-previewer`) | باز کردن در Kindle Previewer |

`MRI-kindle.epub` را به اپل ندهید: آن نسخهٔ ساده‌شده‌ای است که برای مبدلِ آمازون ساخته
می‌شود. اپل EPUBِ اصلی را می‌گیرد.

---

### دو کتاب

مخزن دو کتاب دارد. این راهنما برای هر دو به کار می‌رود؛ دستورها را در پوشه همان کتاب اجرا کنید:

- **کتاب همراه** (بازنویسی): ریشه مخزن؛ نسخه کیندل آن `MRI-companion-kindle.epub` است.
- **کتاب نخست**: پوشه `editions/first/`، پروژه‌ای مستقل؛ نسخه کیندل آن `MRI-kindle.epub` است (در `_release/`: `MRI-first-book-kindle.epub`).

**همه نسخه‌های انتشار هر دو کتاب، با یک دستور:**

```powershell
python tools\build_release.py              # همه چیز؛ نتیجه در _release\first\، _release\companion\ و _site\
python tools\build_release.py companion    # یک کتاب؛ گزینه‌ها: --whole، --volumes، --reuse، --app
```

| در `_release\<book>\` | کتاب نخست | کتاب همراه |
|---|---|---|
| همه کتاب: `.pdf`، `.epub`، `-kindle.epub`، `-kindle-cover.jpg/.tif` | `MRI-first-book…` | `MRI-companion…` |
| هر یک از یازده جلد، همان پنج پرونده، در `volumes\` | `MRI-first-book-volume-NN…` | `MRI-companion-volume-NN…` |

گزینه `--app` یک برنامه ویندوز با هر دو کتاب هم می‌سازد: `_release\MRIStudyGuide_….msix`.

این برنامه در رونوشت‌هایی زیر `_render\` کار می‌کند، هر EPUB را با epubcheck و هر نسخه کیندل را با `kindle_audit.py`
می‌سنجد، و اگر یکی رد شود هیچ پرونده‌ای را در `_release\` نمی‌گذارد. ساختن یک جلد به‌تنهایی:
`python tools\build_volume.py 3 --book first` (نتیجه در `_volumes\`).

**شماره جلد** روی جلد کتاب، در عنوان (صفحه عنوان، فروشگاه و برنامه کتاب‌خوان) و در صفحه آغاز هر جلد نوشته می‌شود. روی
جلد هر مجلد همان طرح تأییدشده کتاب است که `cover/volume.tex` شماره، عنوان و فصل‌ها را روی آن چاپ می‌کند. هر مجلد شناسه
ثابت خود را دارد (`ident` در `tools/build_volume.py`).

برنامه `python tools/build_site.py` نسخه وب و پرونده‌های هر دو کتاب را همراه صفحه فرود `site/index.html` در `_site/`
می‌گذارد. GitHub Pages هر دو سایت و همه پرونده‌ها را دارد؛ GitLab Pages هر دو سایت را دارد و برای پرونده‌ها به GitHub Pages
پیوند می‌دهد. پوشه `_site/` (حدود ۵۷۰ مگابایت) در مخزن commit می‌شود: گیت‌هاب چیزی نمی‌سازد و فقط همین پوشه را منتشر
می‌کند. پس تغییر متن تنها پس از `build_release.py` و commit کردن `_site/` به خواننده می‌رسد. هر PDF و EPUB تازه در
تاریخچه گیت می‌ماند؛ `_site/` را برای هر انتشار commit کنید، نه برای هر تغییر کوچک. هر کتاب جلد و `identifier` ثابت خود را در `_quarto.yml` دارد. این شناسه را هرگز
تغییر ندهید، چون فروشگاه‌ها کتاب را با آن می‌شناسند.

---

## ۳. زنجیرهٔ ابزار

### ۳٫۱ نسخه‌هایی که کتاب با آن‌ها راستی‌آزمایی شد

| ابزار | نسخه | کاربرد | نصب با |
|---|---|---|---|
| Git | 2.52 | کنترلِ نسخه | `winget install Git.Git` |
| Quarto | 1.11.9 (Pandoc 3.10 درونِ خودش) | رِندرِ HTML، PDF و EPUB | `winget install Posit.Quarto` |
| TinyTeX | TeX Live 2026، LuaHBTeX 1.24.0 | PDF، شکل‌ها، معادله‌های کیندل | `quarto install tinytex --update-path` |
| بسته‌های TeX | ۳۹ بستهٔ فهرست‌شده در [`tools/tex-packages.txt`](../tools/tex-packages.txt) | توضیحِ هر گروه در همان فایل | `tlmgr install …` |
| Python | 3.14.1 (هر 3.10 به بالا) | همهٔ ابزارهای ساخت | `winget install Python.Python.3.14` |
| بسته‌های پایتون | PyMuPDF 2.1، pypdfium2 5.15، Pillow 13، numpy 2.5، PyYAML 6.0 ([`requirements.txt`](../requirements.txt)) | شکل‌ها، نسخهٔ کیندل، بررسی‌ها | `pip install -r requirements.txt` |
| Java | 25 LTS (Temurin JRE، قابل‌حمل در `.tools/`) | اجرای epubcheck | `python tools/verify_epub.py --install-tools` |
| epubcheck | 5.4.0 (در `.tools/`) | همان اعتبارسنجی که فروشگاه‌ها اجرا می‌کنند | همان فرمان |
| Kindle Previewer | 4.0.4 (اختیاری؛ ویندوز/مک) | بررسیِ تبدیلِ خودِ آمازون | `winget install Amazon.KindlePreviewer` |
| فونت‌ها | Vazirmatn (در `fonts/`)، Latin Modern (از TeX) | متن، کد، ریاضی | نیازی به نصب نیست |

**لازم نیست:** نصبِ سیستمیِ Vazirmatn، Pandocِ جداگانه (Quarto از Pandocِ خودش استفاده
می‌کند)، `make` روی ویندوز، یا دسترسیِ مدیر (فقط نصب‌کننده‌های winget برای Git/Python/Quarto
ممکن است تأیید بخواهند).

`python tools/check_env.py` همهٔ این‌ها و تنظیماتِ گیتِ بخشِ ۷ را می‌سنجد و برای هر کمبود،
فرمانِ رفعِ آن را چاپ می‌کند.

### ۳٫۲ کارهایی که `tools/setup_windows.ps1` انجام می‌دهد

این‌ها گام‌های دستی‌ای است که اسکریپت خودکار می‌کند؛ هر گامی که از پیش انجام شده باشد رد
می‌شود.

1. **Git، Python و Quarto** با winget. `python`ی که فقط stubِ فروشگاهِ مایکروسافت
   (`…\WindowsApps\python.exe`) باشد به حساب نمی‌آید.
2. **TinyTeX** با `quarto install tinytex --update-path` (در `%APPDATA%\TinyTeX`).
3. **بسته‌های TeX:** هر سطرِ `tools/tex-packages.txt` با `kpsewhich` بررسی و فقط کمبودها
   نصب می‌شوند (`tlmgr update --self` و سپس `tlmgr install …`). در آزمونِ اتاقِ تمیز،
   TinyTeXِ تازه `luatexbase ctablestack pgfplots fvextra` را نداشت.
4. **نمایهٔ فونت:** `OSFONTDIR` را به پوشهٔ `fonts\` مخزن می‌گذارد و
   `luaotfload-tool --update --force` را اجرا می‌کند تا LuaTeX فونتِ Vazirmatn را با **نام**
   پیدا کند (بخشِ ۶).
5. **بسته‌های پایتون** با `python -m pip install -r requirements.txt`. بدونِ دسترسیِ مدیر،
   pip در پروفایلِ کاربر نصب می‌کند.
6. **جاوا و epubcheck** با `python tools\verify_epub.py --install-tools` که در `.tools\`
   دانلود می‌کند.
7. **Kindle Previewer 4**، فقط با `-WithKindlePreviewer`.
8. **تنظیماتِ گیت** برای این مخزن: `core.quotepath false`، `core.longpaths true`، و اگر
   داده شده باشد نام و ایمیلِ شما.
9. **بررسیِ پایانی** با `python tools\check_env.py`.

### ۳٫۳ لینوکس و مک

همان گام‌ها به‌صورتِ دستی. گردشِ کارِ CI
([`.github/workflows/full-build.yml`](../.github/workflows/full-build.yml)) نسخهٔ آزموده‌شدهٔ همین
دستور روی لینوکس است؛ آزمونِ اتاقِ تمیزِ بالا روی ویندوز بود.

```bash
# Quarto: https://quarto.org/docs/get-started/  (macOS: brew install --cask quarto)
quarto install tinytex --update-path            # سپس یک ترمینالِ تازه باز کنید
tlmgr update --self                             # TinyTeXِ تازه ممکن است تا این اجرا نشود، نصب را رد کند
tlmgr install $(grep -v '^\s*#' tools/tex-packages.txt | awk 'NF {print $1}')
OSFONTDIR="$PWD/fonts" luaotfload-tool --update --force
python3 -m venv .venv && . .venv/bin/activate   # .venv/ در گیت نادیده گرفته می‌شود
pip install -r requirements.txt
python tools/verify_epub.py --install-tools     # جاوا و epubcheck در .tools/
git config core.quotepath false
python tools/check_env.py
python tools/build_all.py
```

Kindle Previewer فقط برای ویندوز و مک وجود دارد. روی لینوکس نسخهٔ کیندل باز هم ساخته و با
epubcheck و `kindle_audit.py` بررسی می‌شود.

---

## ۴. گردشِ کارِ ساخت

`python tools/build_all.py` این گام‌ها را به ترتیب اجرا می‌کند و در نخستین خطا می‌ایستد.
زمان‌ها از ساختِ اتاقِ تمیز است (هر ۲۲۸ شکل از صفر)؛ ساختِ دوباره پس از ویرایشِ متن، گامِ ۲
را رد می‌کند.

| گام | فرمانی که اجرا می‌کند | چه می‌کند | زمان |
|---|---|---|---|
| ۱ | `tools/check_env.py` | اگر ابزارِ لازمی نباشد، شروع نمی‌کند | چند ثانیه |
| ۲ | `tools/build_diagrams.py` | هر `diagrams/*.tex` را که PDF/SVGاش نیست، از منبع کهنه‌تر است یا هرگز بریده نشده کامپایل می‌کند (LuaLaTeX، سپس PyMuPDF آن را به PDFِ تنگ برای چاپ و SVG برای وب می‌بُرد) | حدودِ ۲۰ دقیقه |
| ۳ | `quarto render` | وب‌سایت، PDF و EPUB **در یک رِندر**؛ سپس قلابِ post-renderِ Quarto فایلِ `tools/fix_epub.py` را اجرا می‌کند که آنچه نویسندهٔ EPUBِ Pandoc برای epubcheck/اپل به‌جا می‌گذارد را اصلاح می‌کند | حدودِ ۴۵ دقیقه |
| ۴ | `tools/build_kindle_epub.py` | `MRI-kindle.epub` را می‌سازد: معادله به متنِ یونیکد یا PNG، شکل به PNG (حداکثر ۵٫۵ مگاپیکسل)، شکستنِ سطرهای کد، فهرستِ دوسطحی | حدودِ ۳ دقیقه |
| ۵ | `tools/make_kindle_cover.py` | `cover/cover.pdf` را به جلدِ تبلیغاتیِ KDP (JPEG و TIFF) تبدیل می‌کند | چند ثانیه |
| ۶ | `tools/verify_epub.py --epubcheck-only` و `tools/kindle_audit.py` | epubcheck روی هر دو EPUB، سقفِ ۵٫۶ مگاپیکسلیِ تصویر در اپل، ممیزیِ راهنمای کیندل | حدودِ ۲ دقیقه (با `--kindle-previewer` حدودِ ۵۵ دقیقه بیشتر) |
| ۷ | مقایسهٔ `git status` پیش و پس از ساخت | هر چیزی که ساخت بیرون از پوشه‌های نادیده‌گرفته عوض کرده باشد را فهرست می‌کند (معمولاً هیچ) | چند ثانیه |

گزینه‌ها:

| گزینه | اثر |
|---|---|
| `--kindle-previewer` | EPUBِ کیندل را با Kindle Previewer هم تبدیل می‌کند (ویندوز/مک، حدودِ ۵۵ دقیقه بیشتر) و KPF را در `_book/kindle-preview/` نگه می‌دارد. EPUBِ اصلی تبدیل نمی‌شود: Previewer ساعت‌ها روی حدودِ ۴۰٬۰۰۰ عبارتِ MathMLِ آن می‌ماند |
| `--skip-render` | HTML/PDF/EPUBِ موجود در `_book/` را دوباره به کار می‌برد (فقط نسخهٔ کیندل، جلد و بررسی‌ها) |
| `--force-diagrams` | همهٔ ۲۲۸ شکل را دوباره می‌سازد |
| `--no-kindle`، `--no-verify` | آن گام‌ها را رد می‌کند |

### هنگامِ نوشتن

| چه چیزی را تغییر دادید | چه اجرا کنید |
|---|---|
| متنِ فصل (`chapters/*.qmd`، `appendices/*.qmd`) | `quarto preview` برای پیش‌نمایشِ زندهٔ HTML؛ پیش از انتشار `python tools/build_all.py` |
| یک شکل (`diagrams/*.tex`) | `python tools/build_all.py` (فقط همان شکل را می‌سازد) یا `python tools/build_diagrams.py <نامِ-شکل>` |
| سرفصل (`outline/chapters.yml`) | نخست `python tools/gen_stubs.py`؛ این فهرستِ فصل‌ها در `_quarto.yml` را دوباره تولید می‌کند، پس هرگز آن فهرست را دستی ویرایش نکنید |
| هر تنظیمِ دیگری در `_quarto.yml` | همان تغییر را در قالبِ `_quarto.yml` درونِ `tools/gen_stubs.py` هم بدهید، وگرنه اجرای بعدیِ `gen_stubs.py` آن را برمی‌گرداند |
| خط‌لولهٔ متنِ PDF (`theme/pdf-copytext.lua`) | `python tools/pdf_text_check.py OLD.pdf NEW.pdf --geometry`؛ سپس چند سطر را در Chrome، Edge و Firefox کپی کنید |

---

## ۵. پیش از انتشار

`build_all.py` سه بررسیِ نخست را خودش اجرا می‌کند.

- **epubcheck** روی هر دو EPUB بدونِ خطا و بدونِ هشدار (۰/۰) است. اپل و KDP با خطاهای آن
  رد می‌کنند.
- **اندازهٔ تصویر:** هیچ تصویری بزرگ‌تر از ۵٫۶ مگاپیکسل نیست (سقفِ ITMS-9000ِ اپل).
  `verify_epub.py` این را برای هر دو کتاب می‌سنجد.
- **`kindle_audit.py`** همهٔ بررسی‌ها را می‌گذراند: قاعده‌های راهنمای انتشارِ کیندل 2026.3
  که هیچ ابزارِ دیگری گزارش نمی‌کند.
- **Kindle Previewer:** `python tools/build_all.py --skip-render --kindle-previewer` باید
  *Success*، *Enhanced Typesetting: Supported*، ۰ خطا و ۰ مشکلِ کیفی گزارش کند. سپس KPF را
  باز کنید و چند فصلِ دارای کد و معادله را ببینید.
- **فرمِ KDP:** زبان را **فارسی** انتخاب کنید. ناهماهنگی با `<dc:language>fa</dc:language>`
  رایج‌ترین علتِ «internal error»ِ KDP است.

---

## ۶. تله‌ها (به بهای گزاف آموخته‌شده)

- **هرگز قالب‌ها را تک‌تک رِندر نکنید.** هر `quarto render` نخست `_book/` را خالی می‌کند؛
  پس `quarto render --to pdf` وب‌سایت، EPUBها و فایل‌های کیندل را پاک می‌کند. یک
  `quarto render` (همهٔ قالب‌ها) یا `build_all.py` را اجرا کنید.
- **«os error 32 … remove '…\_book'»:** برنامه‌ای `_book/` را باز نگه داشته و Quarto
  نمی‌تواند جایگزینش کند. پنجره‌های Explorer، ترمینال‌هایی که پوشهٔ جاری‌شان درونِ آن است و
  نمایشگرهای PDF/EPUBی که فایلی از آن را نشان می‌دهند ببندید. `check_env.py` این را
  می‌آزماید.
- **Quarto برای این پروژه بستهٔ TeX نصب نمی‌کند.** `_quarto.yml` گزینهٔ
  `latex-auto-install: false` را دارد، چون نصب‌کنندهٔ خودکار بستهٔ ناموجودِ
  `hyphen-persian` را می‌خواهد و رِندر را می‌شکند. پس هر بسته باید در
  `tools/tex-packages.txt` باشد. به‌روزرسانی‌های TeX Live گاهی بسته‌ها را جدا می‌کنند: در
  2026، `nameref` از `hyperref` جدا شد و PDF با `nameref.sty not found` شکست خورد. بستهٔ تازه
  را به فهرست بیفزایید.
- **Vazirmatn با نام:** قلمِ کدِ PDF برای نویسه‌های فارسی به Vazirmatn پناه می‌برد و این
  جایگزین، فونت را با نام پیدا می‌کند. روی رایانه‌ای که Vazirmatn در ویندوز نصب نیست، LuaTeX
  نسخهٔ درونِ مخزن را فقط وقتی می‌بیند که `OSFONTDIR` به `fonts/` اشاره کند؛ وگرنه پایانِ
  ساختِ PDF با `cannot find file ''` می‌شکند. `setup_windows.ps1`، `build_all.py`،
  `build_diagrams.py` و `build_kindle_epub.py` این را مدیریت می‌کنند؛ برای `quarto render`ِ
  دستی، `OSFONTDIR` را خودتان تنظیم کنید. همین خطا روی خودِ رایانهٔ توسعه هم رخ داد (یک
  به‌روزرسانیِ TeX نمایهٔ فونت را کهنه گذاشته بود)، پس فقط مشکلِ رایانهٔ تازه نیست.
- **ساختِ نیمه‌کارهٔ شکل:** شکلی که ساختش پس از LuaLaTeX و پیش از برش متوقف شود، بومِ
  کاملِ ۳۴۰۲ پوینتی را با نقاشی در یک گوشه نگه می‌دارد. تاریخش از منبع تازه‌تر است، پس
  به‌روز به نظر می‌رسد. در PDF به‌صورتِ یک قابِ بزرگِ تقریباً خالی چاپ شد و در کیندل به
  تصویری ۱۱٫۶ مگاپیکسلی تبدیل شد که اپل رد کرد. `build_all.py` اکنون هر شکلی را که PDFاش
  هرگز بریده نشده دوباره می‌سازد.
- **Kindle Previewer:**
  - در هر لحظه **فقط یک تبدیل**؛ دو تبدیلِ هم‌زمان هر دو بی‌هیچ خطایی خروجیِ خالی می‌دهند.
  - تبدیلِ کاملِ کتاب حدودِ ۵۵ دقیقه طول می‌کشد.
  - تبدیلی که کشته شود پوشهٔ `%TEMP%\kpr_cli_<name>_epub` را به‌جا می‌گذارد و پس از آن هر
    تبدیلِ فایلی با همان نام در چند ثانیه در «Pre-processing» شکست می‌خورد.
    `verify_epub.py` پیش از تبدیل آن پوشه را پاک می‌کند.
  - نسخهٔ ۳ با نخستین اجرا خودش را به نسخهٔ ۴ (یک برنامهٔ MSIX) ارتقا می‌دهد.
- **نامِ فارسیِ فایل و جاوا:** روی ویندوز، JVM نامِ فارسیِ EPUB را `????` دریافت می‌کند و
  epubcheck «File not found» می‌دهد. `verify_epub.py` یک کپی با نامِ اَسکی را می‌سنجد.
- **stubِ پایتون:** `python` ممکن است جانگهدارِ فروشگاهِ مایکروسافت باشد. `check_env.py`
  آن را نشان می‌دهد؛ پایتونِ واقعی نصب کنید (بخشِ ۳٫۱).
- **کد در کیندل:** کیندل فقط `white-space: normal | nowrap` را پشتیبانی می‌کند، پس `<pre>`
  هرگز نمی‌شکند و سطرهای بلند از صفحه بیرون می‌زنند. `build_kindle_epub.py` هر قطعه‌کد را
  به سطرهای شکسته‌شونده بازنویسی می‌کند و اگر سطرِ بلندِ `<pre>` برگردد، `kindle_audit.py`
  شکست می‌خورد.
- **رنگِ نحوِ زبان‌های تازه:** Pandoc برای Gmsh، Elmer و GetDP رنگ‌آمیزی ندارد؛
  `theme/syntax/*.xml` تعریف‌های نحوِ KDE را برای آن‌ها می‌افزاید. برای زبانی دیگر، یک فایلِ
  XML آن‌جا بیفزایید، آن را زیرِ `syntax-definitions:` در **هر دو** `_quarto.yml` و
  `tools/gen_stubs.py` ثبت کنید و نامش را زبانِ بلوکِ کد بگذارید.
- **دانلودی که 403 می‌دهد:** برخی سرورها (APIِ جاوای Adoptium) عاملِ کاربرِ پیش‌فرضِ
  پایتون را رد می‌کنند. `verify_epub.py` یک عاملِ کاربرِ عمومی می‌فرستد.

---

## ۷. گیت: چه پیگیری می‌شود و چه ساخته می‌شود

**پیگیری‌شده (منبع):**
- `chapters/`، `appendices/`، `index.qmd`، `outline/`، `glossary/`، `templates/`،
  `references/`
- `diagrams/*.tex`، `theme/`، `tools/`، `fonts/`
- `cover/` (`cover.tex`، `cover.pdf`، `cover.png`)
- `_quarto.yml`، `requirements.txt`، `.github/`، `docs/`

**نادیده‌گرفته (ساخته‌شده؛ هر زمان پاک‌کردنش بی‌خطر است):**

| مسیر | دوباره ساخته می‌شود با |
|---|---|
| `_book/` | `build_all.py`. هرگز آن را از نادیده‌گرفتن خارج نکنید: حدودِ ۴۰۰ مگابایت است و فایلِ ۲۶۰ مگابایتیِ `.kpf` به‌تنهایی از سقفِ ۱۰۰ مگابایتیِ هر فایل در گیت‌هاب بزرگ‌تر است، پس push رد می‌شود |
| `.quarto/` | Quarto |
| `.kindle-build/` | `build_kindle_epub.py` |
| `.tools/` | `verify_epub.py --install-tools` |
| `diagrams/*.pdf`، `*.svg`، `*.aux`، `*.log`، `*.xdv` | `build_all.py` (ساختِ دوبارهٔ هر ۲۲۸ شکل حدودِ ۲۰ دقیقه طول می‌کشد) |
| `__pycache__/`، `.venv/` | پایتون |
| `smoke-test.pdf`، `smoke-test.html`، `smoke-test_files/` | رِندرِ `smoke-test.qmd` |
| `_*.py`، `_*.txt` | هیچ؛ بنا به قرارداد این‌ها فایل‌های چرک‌نویس‌اند |
| `.claude/`، `CLAUDE.local.md` | هیچ؛ تنظیماتِ شخصیِ Claude Code برای همین رایانه (قاعده‌های مجوز، مسیرهای مطلق). هرگز commit نشوند |

**تنظیمات:**
- `.gitattributes` همهٔ فایل‌های متنی را با پایانِ سطرِ LF ذخیره می‌کند. روی ویندوز، با
  `core.autocrlf=true`ِ پیش‌فرضِ گیت، نسخهٔ کاری CRLF دارد؛ هشدارِ «CRLF will be replaced by
  LF» طبیعی و بی‌خطر است.
- `core.quotepath false` نام‌های فارسیِ فایل را در `git status` به‌صورتِ متن نشان می‌دهد.
- `core.longpaths true` از سقفِ ۲۶۰ نویسه‌ایِ ویندوز درونِ `_book/` جلوگیری می‌کند.

**فهرستِ بررسیِ پیش از commit:**
1. `python tools/build_all.py` را اجرا کنید. گامِ پایانیِ آن گزارش می‌دهد «the build left the
   git working tree as it found it».
2. `git status` فقط فایل‌های منبعی را نشان می‌دهد که قصدِ تغییرشان را داشتید.
3. commit و push کنید. CI چیزی نمی‌سازد و فقط `_site/` را منتشر می‌کند. پیش از هر انتشار
   `python tools/build_release.py` را اجرا کنید (epubcheck و بررسی کیندل در آن است). `full-build.yml` را می‌توان دستی از
   بخش *Actions* اجرا کرد: هر دو کتاب را از منبع می‌سازد و چیزی منتشر نمی‌کند. انتشار را یک بار در
   *Settings → Pages → Source: GitHub Actions* فعال کنید.
