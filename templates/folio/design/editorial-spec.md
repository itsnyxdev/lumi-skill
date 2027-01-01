# `folio` — Editorial Specification

**Booklet type:** Formal academic study booklet and monograph chapter (*جزوهٔ رسمی و کتاب‌گونه*).
**Primary language direction:** Persian (RTL) first, with full structural parity for English (LTR), Arabic, and bilingual technical prose.

---

## 1. Audit of the Previous `folio` Edition (Editorial Flaws Removed)

An editorial review of the previous `folio` template (`sample.html` and its rendered A4 pages) surfaced five structural problems that undermined its university-press character:

1. **Blog and SaaS headline voice.** The chapter title and every section heading were written as Medium-style assertion sentences (e.g., *"Fourier series converge to jump midpoints, yet Gibbs overshoot never vanishes"*). Formal books use calm, canonical noun phrases so a reader can scan and return to topics by name.
2. **Documentation and workbook UI intrusion.** The header carried a boxed pill badge beneath the subtitle; the end of the chapter mixed a SaaS checkbox list (*"Verification before Section 2.5"* with checked, unchecked, and disabled states), a docs-style *"Next step"* callout, and a dashed workbook answer box. None of these belong in a formal monograph chapter.
3. **Fake RTL.** `sample.html` was authored only in English and relied on a JavaScript direction toggle rather than a genuine Persian-first lesson with natural Persian prose, numerals, punctuation, and isolated LTR mathematics.
4. **Component sprawl and semantic misuse.** Callout boxes overlapped in purpose, and `Example 2.1` was treated as a proof by attaching a Q.E.D. tombstone (`∎`) to a worked calculation. Proofs and worked examples serve different pedagogical jobs and must be separated.
5. **Dead margin space on note-free pages.** Treating the outer margin lane as a permanent wide column left roughly 30% of the page width empty on pages with no margin notes. Editorially, margin annotations should appear only when they add genuine scholarly value, and pages without notes should not require filler to look balanced (grid geometry is handed to the Book Designer).

---

## 2. Reader, Reading Situation & Template Differentiation

- **Reader:** University undergraduates, graduate students, serious self-learners, and instructors preparing authoritative lecture notes or course monographs in mathematics, sciences, engineering, or humanities.
- **Reading situation:** Sustained, linear reading at a desk—either on printed A4/B5 sheets bound as a booklet or as a PDF on a tablet or laptop—where the reader traces an argument from definition to theorem to proof, compares results in tables, and returns later to cite numbered equations or theorems.
- **Position in the Lumi family:**
  - `breeze`: Screen-first conceptual and technical brief.
  - **`folio` (this template)**: Formal, book-like academic booklet and monograph chapter—authoritative, unhurried, and structured for deep reading and clean print.
  - `margin`: Active-recall Cornell note sheet.
  - `sketch`: Engineering practice workbook with drawing and writing pads.
  - `spark`: Dense two-column quick reference and formula sheet.
  - `chalk`: Monochrome photocopiable worked-problem sheets.

---

## 3. Page Types & Structural Sequence

A complete `folio` booklet is assembled from up to six page types. Single-chapter handouts begin directly at the Chapter Opener; multi-chapter booklets include the Cover and Contents.

| # | Page Type | When Included | Required Elements | Optional Elements |
|---|---|---|---|---|
| 1 | **Cover / Title Page** | Multi-chapter booklet | Course or series name, booklet title, author/instructor | Institution, academic term, edition or revision date |
| 2 | **Table of Contents** | 3 or more chapters | Chapter numbers, canonical titles, page numbers | Major section (`H2`) sub-entries |
| 3 | **Chapter Opener** | First page of every chapter | Chapter number, canonical `H1` title, compact metadata line (subject, sections covered, level), opening lead paragraph | Subtitle, historical epigraph (`blockquote`), brief section roadmap |
| 4 | **Body Pages** | Core instructional flow | Numbered `H2` sections, connected prose, formal blocks (theorems, equations, proofs, examples, figures, tables) | Margin annotations, remarks, cautions, short computational listings |
| 5 | **Exercises** | End of chapter | Section heading, numbered graded exercises (`2.1`, `2.2`, ...) | Brief instruction line (e.g., assumed results), section cross-references |
| 6 | **Chapter Summary** | Closing capstone (before or after Exercises; in single-chapter booklets, immediately before Exercises) | Concise synthesis of core theorems, referenced equation numbers, and conceptual takeaways | Brief pointer to the next chapter's topic in prose |

---

## 4. Heading Hierarchy & Explanation–Practice Rhythm

### Heading Levels (Strictly 3 Levels Inside a Chapter)

- **`H1` — Chapter Title (once per chapter):** A concise, canonical noun phrase naming the chapter's subject (e.g., *سری‌های فوریه و همگرایی دیریکله* / *Fourier Series and Dirichlet Convergence*). Never an assertion sentence or clickbait headline.
- **`H2` — Major Section (`۲.۱ ...` / `2.1 ...`):** Numbered thematic noun phrase marking a distinct stage of the argument.
- **`H3` — Subsection or Exercise Group:** Used sparingly when a major section genuinely divides into two self-contained parts or to title the end-of-chapter Exercises block.
- **`H4`–`H6`:** Disallowed in standard chapters. Use bold run-in lead-ins at the start of a paragraph (e.g., **گام ۱ (زوجیت).**) instead of deeper heading levels.

### Rhythm Between Explanation and Practice

Every major section follows a calm, predictable scholarly arc:

1. **Setup prose** — motivates the concept and defines notation in natural paragraphs.
2. **Formal anchor** — states the canonical equations (`callout-formula`) or theorem/definition (`callout-note`).
3. **Justification or boundary** — proves the claim (`.proof`), notes a simplifying symmetry (`callout-tip`), or warns where intuition fails (`callout-warning`).
4. **Concrete grounding** — illustrates the theory through a worked example (`callout-example`), quantitative figure (`figure`), comparative table (`table`), or short numerical check (`pre/code`).

**Pacing rules:**
- Never stack more than two formal blocks back-to-back without connecting prose that explains *why* the next block appears.
- Keep practice consolidated in the end-of-chapter **Exercises** section rather than interrupting the theoretical exposition with inline checklists or blank answer pads.

---

## 5. Component Inventory & Editorial Rules

Every component below has **one clear editorial purpose** and maps cleanly to Lumi's Markdown conventions (`export_document.py`). Components that duplicated another component's job have been cut.

### 5.1 Chapter Opener (`.doc-header` + `.doc-lead`)
- **Purpose:** Anchors the chapter's identity, scope, and central mathematical or conceptual arc before section `۲.۱` begins.
- **Required parts:** Chapter number, canonical `H1` title, compact metadata line (subject, section range, level), and a 2–4 sentence lead paragraph.
- **Optional parts:** Clarifying subtitle.
- **When NOT to use:** Never use inside a chapter body, and never attach pill badges, reading-time chips, or interactive controls to the metadata line.
- **Persian sample:**
  > **فصل ۰۲ — سری‌های فوریه و همگرایی دیریکله**
  > *نمایش تناوبی، نرخ زوال ضرایب و رفتار جمع‌های جزئی در مجاورت ناپیوستگی‌ها*
  > آنالیز حقیقی و هارمونیک · بخش‌های ۲.۱ تا ۲.۴ · دورهٔ کارشناسی ارشد و سال آخر کارشناسی
  >
  > هر تابع متناوب با دورهٔ تناوب ۲π که به‌صورت تکه‌به‌تکه پیوسته‌مشتق‌پذیر باشد، در تمام نقاط پیوستگی دقیقاً با مقدار سری فوریهٔ خود برابر است و در هر ناپیوستگی پرشی به میانگین حدهای چپ و راست همگرا می‌شود. درجهٔ همواری تابع سرعت زوال ضرایب را تعیین می‌کند، اما وجود حتی یک پرش، جهشی پایدار به اندازهٔ ۸٫۹۵٪ ارتفاع پرش را در نرم یکنواخت بر جای می‌گذارد.

### 5.2 Theorem / Definition / Proposition (`> [!NOTE]` → `.callout-note`)
- **Purpose:** States a formal definition, axiom, proposition, or theorem that subsequent arguments and exercises cite by number.
- **Required parts:** Numbered scholarly title (`قضیهٔ ۲.۱ · ...`, `تعریف ۲.۱ · ...`, `گزارهٔ ۲.۱ · ...`) and complete, self-contained formal statement.
- **Optional parts:** Highlighted key phrase (`==...==`), display equation, inline source tag.
- **When NOT to use:** Do not use for casual tips, historical trivia, or informal summaries; use Remark or Margin Annotation instead.
- **Persian sample:**
  > **قضیهٔ ۲.۱ · همگرایی نقطه‌ای دیریکله–جردن**
  > فرض کنید تابع $f$ متناوب با دورهٔ ۲π و روی بازهٔ $[-\pi, \pi]$ تکه‌به‌تکه پیوسته‌مشتق‌پذیر باشد؛ یعنی حداکثر تعداد متناهی ناپیوستگی پرشی داشته باشد که در هر یک، حدهای یک‌سویهٔ $f(x^+)$ و $f(x^-)$ و نیز مشتق‌های یک‌سویه موجود باشند. در این صورت به ازای هر $x \in \mathbb{R}$، دنبالهٔ جمع‌های جزئی به ==میانگین حسابی حدهای چپ و راست== همگرا می‌شود و به‌ویژه در هر نقطهٔ پیوستگی داریم $S_N f(x) \to f(x)$ [منبع: اشتاین و شاکارچی، فصل ۲].

### 5.3 Formal Proof (`.proof`)
- **Purpose:** Presents a rigorous, deductive justification of a theorem, lemma, or proposition, explicitly closed by the Q.E.D. tombstone (`∎`).
- **Required parts:** Lead-in label (`اثبات.` / `Proof.`), deductive chain of steps, and closing tombstone (`∎`).
- **Optional parts:** Inline display equations and cross-references to numbered equations.
- **When NOT to use:** Never use for numerical illustrations or worked examples. Never attach `∎` to a worked example.
- **Persian sample:**
  > **اثبات.** با جای‌گذاری ضرایب اویلر–فوریه از رابطه‌های (۲.۲) و (۲.۳) در تعریف جمع جزئی $S_N f(x)$ و جابه‌جایی جمع متناهی با انتگرال، با کمک اتحاد مثلثاتی $\cos(nx)\cos(ny) + \sin(nx)\sin(ny) = \cos(n(x-y))$ به نمایش پیچشی می‌رسیم. سپس با تغییر متغیر $t = x - y$ و استفاده از تناوبی بودن تابع $f$، حاصل‌جمع هندسی $\frac{1}{2} + \sum_{n=1}^{N} \cos(nt)$ به صورت بستهٔ هستهٔ دیریکله ساده می‌شود و حکم برقرار است. ∎

### 5.4 Numbered Equations (`> [!FORMULA]` → `.callout-formula`)
- **Purpose:** Displays canonical equations that are numbered and referenced later in the chapter.
- **Required parts:** Short descriptive label (`رابطه‌های ۲.۱ تا ۲.۳ · ...`), one or more isolated LTR equations, and right/end-aligned equation numbers `(۲.۱)`.
- **Optional parts:** Domain or index conditions (`n ≥ 0`).
- **When NOT to use:** Do not wrap routine intermediate algebra steps inside a formula block; leave those inline or inside a proof/example.
- **Persian sample:**
  > **رابطه‌های ۲.۱ تا ۲.۳ · انتگرال‌های ضرایب اویلر–فوریه**
  > $f(x) \sim \frac{a_0}{2} + \sum_{n=1}^{\infty} [a_n \cos(nx) + b_n \sin(nx)]$ — (۲.۱)
  > $a_n = \frac{1}{\pi} \int_{-\pi}^{\pi} f(x)\cos(nx)\,dx \quad (n \ge 0)$ — (۲.۲)
  > $b_n = \frac{1}{\pi} \int_{-\pi}^{\pi} f(x)\sin(nx)\,dx \quad (n \ge 1)$ — (۲.۳)

### 5.5 Worked Example (`> [!EXAMPLE]` → `.callout-example`)
- **Purpose:** Demonstrates how a theorem or formula is applied step by step to a concrete problem, ending with an explicit evaluated result (never `∎`).
- **Required parts:** Numbered title (`مثال ۲.۱ · ...`), problem setup, ordered solution steps with bold run-in labels, and explicit final result.
- **Optional parts:** Cross-reference to theorems or equations used.
- **When NOT to use:** Do not use for general deductive proofs (use Formal Proof) or for exercises left to the reader (use Exercises).
- **Persian sample:**
  > **مثال ۲.۱ · بسط سری فوریهٔ موج مربعی واحد**
  > **گام ۱ (فرد بودن تابع).** چون $f(-x) = -f(x)$ است، تمام ضرایب کسینوسی صفر می‌شوند: $a_0 = 0$ و $a_n = 0$ برای همهٔ $n \ge 1$.
  > **گام ۲ (ضرایب سینوسی).** حاصل‌ضرب $f(x)\sin(nx)$ زوج است؛ بنابراین برای $n$ فرد داریم $b_n = \frac{4}{n\pi}$ و برای $n$ زوج $b_n = 0$.
  > **گام ۳ (ارزیابی سری).** با قرار دادن $x = \pi/2$ و استفاده از قضیهٔ ۲.۱، سری کلاسیک گرگوری–لایبنیتس یعنی $\frac{\pi}{4} = \sum_{k=0}^{\infty} \frac{(-1)^k}{2k+1}$ به دست می‌آید.

### 5.6 Scholarly Remark (`> [!TIP]` → `.callout-tip`)
- **Purpose:** Offers a concise observation, symmetry shortcut, or corollary that deepens understanding without interrupting the main theorem–proof chain.
- **Required parts:** Numbered title (`تذکر ۲.۱ · ...`) and 1–4 sentences of focused commentary.
- **Optional parts:** Compact inline formula.
- **When NOT to use:** Do not use for warnings about common mistakes (use Analytical Caution) or for primary theorems (use Theorem/Definition).
- **Persian sample:**
  > **تذکر ۲.۱ · اثر زوجیت و فردیت بر کاهش محاسبات**
  > هرگاه $f$ زوج باشد ($f(-x) = f(x)$)، تمام ضرایب سینوسی صفر می‌شوند و کافی است انتگرال $a_n$ را با ضریب $\frac{2}{\pi}$ روی نیم‌بازهٔ $[0, \pi]$ محاسبه کنیم. به‌طور متقارن، برای تابع فرد تمام $a_n$ها صفرند و تنها $b_n$ها باقی می‌مانند.

### 5.7 Analytical Caution (`> [!WARNING]` → `.callout-warning`)
- **Purpose:** Flags a genuine mathematical or conceptual pitfall where casual intuition fails (e.g., conflating pointwise with uniform convergence).
- **Required parts:** Clear title (`هشدار علمی · ...`) and a concise statement of the misconception plus the true boundary condition.
- **Optional parts:** Quantitative bound or counterexample reference.
- **When NOT to use:** Never use for routine reminders, study-habit advice, or administrative notes.
- **Persian sample:**
  > **هشدار علمی · همگرایی نقطه‌ای قلهٔ ۸٫۹۵٪ را حذف نمی‌کند**
  > با آنکه در هر نقطهٔ ثابت $x$ داریم $S_N f(x) \to f(x)$ و خطای میانگین مربعی نیز به صفر میل می‌کند، خطای ماکزیمم در همسایگی یک ناپیوستگی پرشی با ارتفاع $J$ هیچ‌گاه از حدود $0.0895 \times J$ کمتر نمی‌شود. افزایش $N$ تنها عرض این قله را در نواری به پهنای $O(1/N)$ فشرده می‌کند.

### 5.8 Epigraph / Primary-Source Quotation (`>` → `<blockquote>`)
- **Purpose:** Grounds the chapter or section in an authoritative historical or primary-source excerpt.
- **Required parts:** Verbatim quotation and attribution (`<cite>`).
- **Optional parts:** Inline source tag.
- **When NOT to use:** Do not use `blockquote` as a generic callout box or to highlight your own prose; use Theorem, Remark, or Caution instead.
- **Persian sample:**
  > «معادلات انتشار گرما ساده‌ترین شرایط را بیان می‌کنند و توابعی که حرکت گرما را بازمی‌تابانند، می‌توانند هر شکل دلخواهی به خود بگیرند.»
  > — ژوزف فوریه، *نظریهٔ تحلیلی گرما* (۱۸۲۲) [منبع: فوریه، ۱۸۲۲]

### 5.9 Margin Annotation (`.margin-note` + `.note-ref`)
- **Purpose:** Provides brief historical, bibliographic, or terminological context anchored to a superscript numeral in the body text without breaking reading flow.
- **Required parts:** Matching superscript numeral in prose, note number, short label, and 1–3 sentences of commentary.
- **Optional parts:** Compact formula or publication year.
- **When NOT to use:** Do not place essential definitions, proofs, or long derivations in the margin. Use sparingly (2–4 per chapter); never invent filler notes just to occupy margin space.
- **Persian sample:**
  > **[۱] پیشینهٔ تاریخی:** ژوزف فوریه سری‌های مثلثاتی را در یادداشت سال ۱۸۰۷ به فرهنگستان علوم فرانسه معرفی کرد و در ۱۸۲۲ در *نظریهٔ تحلیلی گرما* منتشر ساخت. لاگرانژ نمایش توابع ناپیوسته با کسینوس‌های هموار را نمی‌پذیرفت و توجیه دقیق آن تنها پس از صورت‌بندی کوشی و دیریکله ممکن شد.

### 5.10 Figure / Scientific Plate (`<figure>` + `<figcaption>`)
- **Purpose:** Visualizes quantitative behavior, geometric relationships, or structural flows that prose alone cannot convey as clearly.
- **Required parts:** Clean vector diagram or plot, numbered caption (`شکل ۲.۱. ...`) stating the analytical takeaway, and accessible title/description.
- **Optional parts:** Data source or numerical computation note inside the caption.
- **When NOT to use:** Do not include decorative illustrations or figures that merely repeat an adjacent table word for word.
- **Persian sample:**
  > **شکل ۲.۱.** مقایسهٔ جمع‌های جزئی $S_3(x)$ (۲ هارمونیک فرد) و $S_{29}(x)$ (۱۵ هارمونیک فرد) برای موج مربعی واحد در بازهٔ $[-\pi, \pi]$. با افزایش $N$، نوسان‌ها به سوی $x = 0$ فشرده می‌شوند اما قلهٔ جهش نزدیک $1.179$ ثابت می‌ماند. منبع: محاسبهٔ عددی از رابطهٔ (۲.۱).

### 5.11 Comparison Table (`<table>` + `<caption>`)
- **Purpose:** Organizes multi-attribute comparisons (such as regularity classes, convergence modes, and decay rates) for rapid scholarly cross-checking.
- **Required parts:** Numbered caption (`جدول ۲.۱. ...`), explicit column headers (`<th scope="col">`), and concise cell values with consistent units/notation.
- **Optional parts:** Source note in the caption.
- **When NOT to use:** Do not use for two-item lists or long prose paragraphs; keep cells compact and scannable.
- **Persian sample:**
  > **جدول ۲.۱.** اثر همواری تابع روی نرخ زوال ضرایب و نوع همگرایی سری فوریه در $[-\pi, \pi]$.
  > | ردهٔ تابع | زوال ضرایب | همگرایی نقطه‌ای | همگرایی یکنواخت | جهش گیبس (٪ پرش) |
  > |---|---|---|---|---|
  > | هموار تناوبی ($C^\infty$) | $O(n^{-k})$ برای هر $k$ | همه‌جا به $f(x)$ | بله (سریع) | ۰٫۰۰٪ |
  > | پیوستهٔ تکه‌به‌تکه هموار | $O(1/n^2)$ | همه‌جا به $f(x)$ | بله (آزمون $M$ وایرشتراس) | ۰٫۰۰٪ |
  > | دارای ناپیوستگی پرشی | $O(1/n)$ | نقطهٔ میانی در پرش‌ها | خیر (فقط دور از پرش‌ها) | ۸٫۹۵٪ |

### 5.12 Computational Listing (`<pre><code>`)
- **Purpose:** Supplies a brief, self-contained numerical or symbolic verification of an analytical result discussed in the preceding prose.
- **Required parts:** Short lead-in sentence stating what the code verifies, and an isolated LTR code block (typically 6–15 lines) with expected output shown in a comment.
- **Optional parts:** Language identifier.
- **When NOT to use:** Do not turn a formal monograph chapter into a software tutorial; omit boilerplate imports, CLI parsers, or multi-page listings.
- **Persian sample:**
  > برای راستی‌آزمایی عددی قلهٔ گیبس، قطعهٔ زیر جمع جزئی $S_{299}(x)$ را در نقطهٔ $x = \pi / 300$ محاسبه و درصد جهش را چاپ می‌کند:
  > ```python
  > import math
  > peak = (4.0 / math.pi) * sum(
  >     math.sin((2 * k - 1) * (math.pi / 300.0)) / (2 * k - 1)
  >     for k in range(1, 151)
  > )
  > # Peak = 1.17898, overshoot = 8.9490%
  > ```

### 5.13 Source Citation Tag (`[Source: ...]` → `.source-tag`)
- **Purpose:** Attributes a theorem, historical fact, or table directly to its textbook, paper, or lecture page.
- **Required parts:** Author/title and section or page reference inside brackets.
- **Optional parts:** Publication year.
- **When NOT to use:** Do not attach a source tag to every sentence; place it once per theorem, quotation, table caption, or major factual claim.
- **Persian sample:**
  > ...که نخستین بار در سال ۱۸۷۳ توسط دو بوآ-ریمون ساخته شد [منبع: کاتزنلسون، فصل اول].

### 5.14 Chapter Summary (`> [!SUMMARY]` → `.callout-summary`)
- **Purpose:** Closes the theoretical exposition by synthesizing the chapter's core results and linking them by theorem and equation number.
- **Required parts:** Title (`جمع‌بندی فصل ۲` / `Chapter 2 Summary`) and 3–4 concise synthesis points.
- **Optional parts:** One-sentence bridge to the next chapter (replacing SaaS *"Next step"* callouts).
- **When NOT to use:** Do not introduce new theorems, new formulas, or unproved claims in the summary.
- **Persian sample:**
  > **جمع‌بندی فصل ۲**
  > - تعامد پایهٔ مثلثاتی در رابطه‌های (۲.۱) تا (۲.۳) امکان محاسبهٔ مستقل هر ضریب فوریه را فراهم می‌کند و تقارن زوج یا فرد نیمی از ضرایب را حذف می‌نماید.
  > - بر پایهٔ قضیهٔ ۲.۱، سری فوریهٔ هر تابع تکه‌به‌تکه پیوسته‌مشتق‌پذیر در نقاط پیوستگی به $f(x)$ و در پرش‌ها به میانگین حدهای چپ و راست همگرا می‌شود.
  > - وجود ناپیوستگی پرشی سرعت زوال ضرایب را به $O(1/n)$ محدود کرده و جهش ۸٫۹۵٪ گیبس را تثبیت می‌کند؛ در فصل بعدی با میانگین‌گیری سزارو (هستهٔ فیر) این جهش برطرف خواهد شد.

### 5.15 End-of-Chapter Exercises (`.exercises` / numbered `<ol>`)
- **Purpose:** Provides graded academic problems that test comprehension, calculation, and theoretical extension after the chapter is read.
- **Required parts:** Section heading (`تمرین‌های فصل ۲` / `Exercises`), numbered prompts (`۲.۱`, `۲.۲`, `۲.۳`), and explicit assumptions/domains.
- **Optional parts:** Cross-reference to a theorem or proposition needed for the solution.
- **When NOT to use:** Do not embed blank workbook answer boxes or checkbox lists inside `folio` exercises; students work these in a separate notebook or in a `sketch`/`chalk` workbook.
- **Persian sample:**
  > **تمرین ۲.۱.** تابع دندانه‌اره‌ای $f(x) = x$ را روی بازهٔ $(-\pi, \pi)$ در نظر بگیرید که با دورهٔ ۲π گسترش یافته است. سری فوریهٔ آن را بیابید و با استفاده از قضیهٔ ۲.۱ نشان دهید که این سری در $x = \pi$ به چه مقداری همگرا می‌شود.

---

## 6. Cut Components & `export_document.py` Compatibility

To keep `folio` unmistakably book-like while preserving 100% compatibility with Lumi's Markdown exporter:

| Legacy / Other-Template Block | Editorial Status in `folio` | Compatibility Rule |
|---|---|---|
| `task-list` (`- [ ]` / `- [x]`) | **Cut from standard `folio` chapters.** Checklists belong to workflows and revision trackers, not formal monographs. | If emitted by `export_document.py`, render as a quiet, unembellished list with no disabled-state SaaS chrome. |
| `answer-box` (`:::answer`) | **Cut from standard `folio` chapters.** Writing pads belong to `sketch` and `chalk`. | If emitted by `export_document.py`, render as a plain, restrained blank frame without lined or grid workbook patterns. |
| Header pill badges & "Next step" docs box | **Removed.** Replaced by plain typographic metadata and `callout-summary`. | Not used in `folio` samples or guides. |

---

## 7. Parallel Sample Lessons

Both parallel sample files share the exact same chapter structure, numbering, mathematical content, margin annotations, table rows, figure specification, code listing, summary, and exercises:

- Persian (RTL primary): [`sample-content.fa.md`](./sample-content.fa.md)
- English (LTR twin): [`sample-content.en.md`](./sample-content.en.md)
