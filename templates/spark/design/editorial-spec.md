# `spark` — Editorial Specification

**Booklet type:** Quick Revision & Formula Sheet (*مرور سریع و فرمول‌نامه*).<br>
**Primary language direction:** Persian (RTL) first, with full structural parity for English (LTR), Arabic, and bilingual STEM study sheets.

---

## 1. Diagnosis of the Previous `spark` Edition (Editorial Flaws & AI Slop Removed)

An audit of the previous `spark` template (`templates/spark/DESIGN.md` and `templates/spark/sample.html`) revealed six editorial and structural flaws that made it look like a cramped SaaS database runbook rather than a calm study and exam-revision sheet:

1. **Technical-documentation / DBA identity.** The previous sample was a PostgreSQL 16 operations sheet (*"SQL query optimization and B-Tree index internals"*, *"Verify five checks before shipping an index"*, *"Pre-deploy"*). This directly contradicted Lumi's core goal of calm educational pages that do not resemble software documentation.
2. **Web-app navigation and SaaS badge slop.**
   - `.edge-index-bar` placed a horizontal bar of clickable web navigation pills directly beneath the header—useless in print and visually noisy, creating a heavy three-band stacked header (`.doc-header` + `.edge-index-bar` + `.sheet-bluf`).
   - Tables relied on SaaS status chips (`.status-chip--pass`, `--warn`, `--fail`, `--neutral` showing `Yes`, `Seek`, `Partial`, `Miss`), turning reference tables into CI/CD dashboards.
   - Callouts repeated uppercase pill tags (`FORMULA`, `CRITICAL LIMIT`, `NEXT STEP`) alongside a header `.doc-badge` (`Spark · 2-Side Sheet`).
   - Section 06 ended with a developer pre-deploy checkbox list (including checked, unchecked, and `disabled` HTML checkboxes) and a docs-style *"NEXT STEP"* box.
3. **Cramped, high-anxiety density (`8.2pt` print body).** Pushing `DENSITY: 9` to force six dense sections onto two A4 sides produced microscopic print typography and tight margins. Calm formula sheets achieve rapid lookup through **grouping, alignment, and hierarchy**—never by shrinking prose to eye-strain sizes.
4. **Blog/slide assertion headings.** Every `H2` was written as a long assertion sentence (e.g., *"Bare columns allow seeks; wrapped columns force scans"*). Under exam revision or desk lookup, students scan by **canonical topic name** (*سینماتیک حرکت بر خط راست*, *قوانین نیوتن و نیروهای متداول*) to locate a relation in under a second.
5. **Fake RTL.** `sample.html` was authored solely in English with a JavaScript direction toggle and a single token Persian sentence tucked into the final callout box.
6. **Missing exam-revision structure.** Equations lacked a consistent pairing with their **validity conditions and SI variable keys**, and there was no compact numerical micro-check showing how to substitute values and verify units under exam conditions.

---

## 2. Target Dials

`FORMALITY: 6 | DENSITY: 7 | ORNAMENT: 1`

- **Formality 6:** Direct, authoritative academic-exam tone. Precise terminology, zero conversational filler, zero developer/SaaS slang.
- **Density 7:** High information-to-space efficiency built from clean grouping, paired formula–condition ledgers, and compact tables—not microscopic body text. Target length for a single-unit revision sheet is **3–4 calm A4 pages** (not crammed onto 2 suffocating sides).
- **Ornament 1:** Zero decorative icons, zero status pills, zero drop shadows, zero web-nav bars. Every structural divider or index number serves lookup speed.

---

## 3. Reader, Reading Situation & Template Differentiation

- **Reader:** High school and entrance-exam students (*کنکور*), university STEM undergraduates (physics, calculus, linear algebra, thermodynamics, circuits, statistics), and adult learners preparing for exams.
- **Reading situation:**
  1. *Pre-exam rapid revision* (days or hours before an exam): scanning every core law in a unit, checking when each formula applies, verifying units, and reviewing classic exam traps.
  2. *Desk lookup companion*: kept open alongside a problem set—printed on A4 sheets (colour or black-and-white photocopy) or viewed on a tablet/phone—to verify a formula, sign convention, or boundary condition in seconds.
- **Position in the Lumi family:**
  - `breeze`: Screen-first conceptual and technical reading (*مطالعهٔ مفهومی و فنی روی نمایشگر*).
  - `folio`: Formal university-press monograph and lecture chapter (*جزوهٔ رسمی و کتاب‌گونه*).
  - `margin`: Active-recall Cornell note-taking sheet (*یادگیری فعال و یادداشت‌برداری*).
  - `sketch`: Engineering practice and drawing workbook with writing/grid pads (*تمرین‌های مهندسی و ترسیمی*).
  - `chalk`: Monochrome photocopiable step-by-step worked problems (*حل تشریحی مسائل و تکثیر کلاسی*).
  - **`spark` (this template):** Calm, high-clarity quick revision and formula sheet (*مرور سریع و فرمول‌نامه*)—structured for rapid lookup of laws, validity conditions, units, comparison tables, and exam traps.

---

## 4. Signature Element (Mandatory, Exactly One)

**The Indexed Formula–Condition Ledger (*نوار فرمول–شرط نمایه‌دار*).**

Every core formula block (`> [!FORMULA]`) is structured as a numbered, self-contained lookup unit (indexed `۱.۱`, `۱.۲`, ... / `1.1`, `1.2`, ...) that **permanently pairs two halves**:
1. **The Canonical Equation** (isolated LTR math with clear symbols), and
2. **The Validity & Units Strip** — a compact, scannable key stating the **exact validity condition** (*شرط اعتبار / Valid when*) and the **variable definitions with SI units**.

Why this belongs exclusively to `spark`:
- `folio` embeds numbered equations inside long discursive prose and proofs.
- `chalk` pairs algebraic steps with line-by-line reasoning for a single solved problem.
- `spark` solves the #1 cause of exam errors: applying a memorized formula outside its valid domain (for example, using constant-acceleration kinematics on a curved track, or setting $f_s = \mu_s N$ when the object is not at the verge of slipping). Pairing every equation with its trigger condition and units makes the sheet genuinely operational for exam revision.

---

## 5. Page Types & Structural Sequence

A standalone `spark` revision sheet begins directly at the **Sheet Opener** (3–4 pages). A multi-chapter exam pack (e.g., an entire semester's formula booklet) adds the **Cover** and **Index/Contents**.

| # | Page Type | When Included | Required Elements | Optional Elements |
|---|---|---|---|---|
| 1 | **Cover** | Multi-unit revision pack (3+ sheets) | Course/exam title, booklet subtitle, covered units, author/instructor | Academic year, edition, standard constants note |
| 2 | **Formula Index / Contents** | Multi-unit revision pack | Numbered unit titles (`۰۱`, `۰۲`, ...), formula range (`۱.۱`–`۴.۶`), page numbers | Core constants & unit-conversion reference box |
| 3 | **Sheet Opener** | Page 1 of every revision sheet | Single-band header: canonical `H1` title, compact scope line (subject, units covered, level), and a 1–2 line **Conventions & Units** baseline (e.g., SI units, $g = 9.8\text{ m/s}^2$, sign rule) | Reference sheet code (e.g., *برگهٔ مرور ۰۱*) |
| 4 | **Reference Body** | Core lookup pages | Numbered `H2` topic sections (`۰۱`–`۰۴`), Indexed Formula–Condition Ledgers, operational definitions, comparison tables, exam-trap warnings, compact schematic diagram, worked micro-check | Decision-shortcut tip, compact numerical verification snippet (≤ 8 lines) |
| 5 | **Rapid Self-Check** | Closing practice block (last page) | 3–4 short 1-minute diagnostic questions testing formula selection, boundary conditions, and trap awareness, paired with a compact verification key | Reference back to the exact formula code (`۱.۳`, `۲.۲`) |
| 6 | **60-Second Recap** | Closing capstone (immediately before or after Rapid Self-Check) | 3–5 bullet invariants to verify before submitting any exam solution (units, sign conventions, domain limits) | Cross-reference to the next revision sheet in the series |

---

## 6. Heading Hierarchy & Explanation–Practice Rhythm

### Heading Levels (Strictly 2 Levels in Standard Sheets, Max 3)

- **`H1` — Sheet Title (once per sheet):** Canonical subject and scope noun phrase (e.g., *مکانیک کلاسیک: سینماتیک، قوانین نیوتن و کار و انرژی*). Never a clickbait sentence or deck assertion.
- **`H2` — Numbered Topic Section (`۰۱ ...` / `01 ...`):** Short, scannable canonical noun phrase (2–5 words) with a leading two-digit index (`۰۱` تا `۰۵`). Serves as the visual anchor for rapid page scanning.
- **`H3` — Sub-group (sparingly):** Used only when a topic section splits into two clearly distinct lookup tables or to label the compact answer key under Rapid Self-Check.
- **`H4`–`H6`:** Disallowed. Use bold run-in lead-ins (**شرط اعتبار:**, **گام ۱:**) instead.

### Rhythm Between Lookup, Explanation, and Micro-Practice

Unlike a textbook (`folio`), `spark` does not teach from scratch through multi-paragraph narratives. Every major section (`۰۱`–`۰۳`) follows a tight, calm **4-beat lookup rhythm**:

1. **1–2 sentence orientation** — frames the physical/mathematical scope and sign convention (no long prose walls).
2. **Formula–Condition Ledger (`[!FORMULA]`)** — presents the governing equations paired immediately with their validity conditions and SI units.
3. **Structural aid** — at most one comparison table (`table`), schematic diagram (`figure`), or decision shortcut (`[!TIP]`) to help the student choose the right relation.
4. **Exam boundary (`[!WARNING]`)** — flags the single most common exam trap for that topic.

After the core reference sections, **Section `۰۴`** provides one **Worked Micro-Check (`[!EXAMPLE]`)** showing how the formulas combine in a 3-step numerical problem, and **Section `۰۵`** closes with the **60-Second Recap (`[!SUMMARY]`)** and **Rapid Self-Check Drills (`.exercises`)**.

**Pacing rules:**
- Keep introductory prose under 3 lines per section.
- Never place two `[!WARNING]` blocks back-to-back; one sharp trap per topic is far more memorable than warning fatigue.
- Never interrupt a formula ledger with blank writing boxes or multi-page derivations.

---

## 7. Component Inventory & Editorial Rules

Every component below has **one clear editorial job** and maps cleanly to Lumi's Markdown conventions (`templates/DESIGN.md`).

### 7.1 Sheet Opener (`.doc-header`)
- **Purpose:** Identifies the revision sheet's subject, scope, and baseline unit/sign conventions in one clean top band.
- **Required parts:** Canonical `H1` title, compact metadata line (subject, units covered, target audience), and a 1–2 sentence conventions baseline (e.g., SI units, $g$, positive axis direction).
- **Optional parts:** Sheet number (e.g., *برگهٔ مرور ۰۱*).
- **When NOT to use:** Never stack a pill navigation bar or a separate "BLUF" banner beneath the header; never attach decorative status badges or reading-time chips.
- **Persian sample:**
  > **مکانیک کلاسیک: سینماتیک، قوانین نیوتن و کار و انرژی**
  > فیزیک پایه ۱ و کنکور ریاضی و تجربی · فصل‌های ۱ تا ۳ · برگهٔ مرور ۰۱
  > *قراردادهای پایه:* تمام رابطه‌ها در دستگاه یکاهای SI بیان شده‌اند؛ شتاب گرانش $g = 9.8\text{ m/s}^2$ و جهت مثبت محورها مطابق نمودار آزاد هر مسئله انتخاب می‌شود.

### 7.2 Indexed Formula–Condition Ledger (`> [!FORMULA]` → `.callout-formula`) — *Signature Element*
- **Purpose:** Displays one or a tightly related group of canonical equations paired directly with their formula codes, validity conditions, and SI variable definitions.
- **Required parts:** Group title, numbered equation(s) in isolated LTR math, explicit **validity condition** (*شرط اعتبار*), and **variable/unit key** (for every symbol not yet defined in the section).
- **Optional parts:** "Missing variable" or "When to use" selector tag inside the ledger row.
- **When NOT to use:** Do not put naked equations without conditions/units here; do not put step-by-step arithmetic substitutions here (use Worked Micro-Check).
- **Persian sample:**
  > **فرمول‌های ۱.۱ تا ۱.۴ · معادلات حرکت با شتاب ثابت**
  > - **(۱.۱)** $v = v_0 + at$ — بدون جابه‌جایی $\Delta x$
  > - **(۱.۲)** $\Delta x = v_0 t + \tfrac{1}{2}at^2$ — بدون سرعت پایانی $v$
  > - **(۱.۳)** $v^2 - v_0^2 = 2a\Delta x$ — مستقل از زمان $t$
  > - **(۱.۴)** $\Delta x = \tfrac{1}{2}(v_0 + v)\,t$ — بدون شتاب $a$
  > **شرط اعتبار:** حرکت بر خط راست با شتاب ثابت ($a = \text{const}$). **یکاها:** $\Delta x\ (\text{m})$، $v, v_0\ (\text{m/s})$، $a\ (\text{m/s}^2)$، $t\ (\text{s})$.

### 7.3 Operational Definition / Core Principle (`> [!NOTE]` → `.callout-note`)
- **Purpose:** States a foundational law, definition, or invariant in compact operational terms (2–4 lines) that governs how the formulas in the section are set up.
- **Required parts:** Concise title naming the law or concept, and a precise operational statement (with optional `==key phrase==` highlight).
- **Optional parts:** Inline source tag (`[Source: ...]`).
- **When NOT to use:** Do not use for multi-paragraph textbook theory, tips/shortcuts (`[!TIP]`), or exam warnings (`[!WARNING]`).
- **Persian sample:**
  > **قوانین سه‌گانهٔ نیوتن و چارچوب لخت**
  > قانون دوم نیوتن ($\sum \vec{F} = m\vec{a}$) تنها در ==چارچوب مرجع لخت== (بدون شتاب) برقرار است. پیش از نوشتن معادلهٔ حرکت، نمودار آزاد جسم (FBD) را جداگانه رسم کنید و محورها را هم‌راستا و عمود بر جهت شتاب برگزینید تا یکی از مؤلفه‌های شتاب صفر شود [Source: هالیدی و رزنیک، فصل ۵].

### 7.4 Decision Shortcut / Formula Selector (`> [!TIP]` → `.callout-tip`)
- **Purpose:** Gives a fast decision rule for choosing the shortest valid method or formula under exam time pressure.
- **Required parts:** Short action-oriented title and 1–3 crisp decision rules (typically `اگر ... ← از ... استفاده کنید`).
- **Optional parts:** Cross-reference to formula codes.
- **When NOT to use:** Do not use for warnings about common mistakes (use Exam Trap) or formal definitions (use Operational Definition).
- **Persian sample:**
  > **انتخاب سریع روش حل: نیرو یا انرژی؟**
  > - اگر **زمان $t$** یا **شتاب $a$** خواسته شده است ← از نمودار آزاد و قانون دوم نیوتن (۲.۱) همراه با سینماتیک (۱.۱ تا ۱.۴) استفاده کنید.
  > - اگر **تندی $v$** بر حسب **ارتفاع یا جابه‌جایی** خواسته شده (به‌ویژه در مسیرهای خمیده) ← مستقیم به سراغ قضیهٔ کار و انرژی (۳.۴) یا پایستگی انرژی مکانیکی (۳.۵) بروید.

### 7.5 Exam Trap / Validity Boundary (`> [!WARNING]` → `.callout-warning`)
- **Purpose:** Flags a high-frequency exam misconception or domain violation, contrasting the wrong habit with the exact rule.
- **Required parts:** Specific title naming the trap, 1-sentence statement of the wrong assumption, and 1–2 sentences giving the correct boundary condition.
- **Optional parts:** Counterexample or limiting case.
- **When NOT to use:** Do not use for general study advice or routine reminders; reserve strictly for real conceptual or algebraic traps (maximum one per section).
- **Persian sample:**
  > **دام امتحانی · اصطکاک ایستایی همیشه برابر $\mu_s N$ نیست**
  > رابطهٔ $f_s = \mu_s N$ تنها **بیشینهٔ** اصطکاک ایستایی در آستانهٔ حرکت را می‌دهد. تا زمانی که جسم ساکن است و نیروی موازی کمتر از $f_{s,\max}$ باشد، اندازهٔ اصطکاک ایستایی دقیقاً برابر با نیروی محرک موازی سطح است ($f_s \le \mu_s N$). همچنین روی سطح شیب‌دار، نیروی عمودی $N$ برابر $mg\cos\theta$ است نه $mg$.

### 7.6 Quick-Lookup Comparison Table (`<table>` + `<caption>`)
- **Purpose:** Consolidates parallel cases (graph interpretations, force classifications, special angles, limit behaviors) into a scannable matrix with plain typographic values—never SaaS status pills.
- **Required parts:** Short numbered caption (`جدول ۱.۱. ...`), explicit column headers (`<th scope="col">`), and concise cell entries with consistent units/symbols.
- **Optional parts:** Brief source reference in the caption.
- **When NOT to use:** Do not use for single-column lists or prose explanations; keep cell text under one line wherever possible.
- **Persian sample:**
  > **جدول ۱.۱.** تفسیر هندسی نمودارهای حرکت بر خط راست.
  > | نمودار | شیب خط مماس | مساحت زیر نمودار | حرکت یکنواخت ($a = 0$) | حرکت با شتاب ثابت ($a \ne 0$) |
  > |---|---|---|---|---|
  > | مکان–زمان ($x\text{–}t$) | سرعت لحظه‌ای $v$ | کاربرد مستقیم ندارد | خط راست با شیب ثابت | سهمی درجهٔ دو |
  > | سرعت–زمان ($v\text{–}t$) | شتاب لحظه‌ای $a$ | جابه‌جایی $\Delta x$ | خط افقی | خط راست با شیب $a$ |
  > | شتاب–زمان ($a\text{–}t$) | نرخ تغییر شتاب (جِرک) | تغییر سرعت $\Delta v$ | منطبق بر محور افقی | خط افقی |

### 7.7 Compact Schematic Diagram (`<figure>` + `<figcaption>`)
- **Purpose:** Shows canonical geometric decompositions, axis choices, or sign conventions (such as a free-body diagram on an incline) that save paragraphs of prose.
- **Required parts:** Clean vector schematic with labelled vectors/angles, numbered caption (`شکل ۲.۱. ...`) stating the governing decomposition, and accessible title/description.
- **Optional parts:** Reference to the matching formula numbers.
- **When NOT to use:** Do not add decorative illustrations or diagrams that repeat an adjacent table without adding spatial clarity.
- **Persian sample:**
  > **شکل ۲.۱.** نمودار آزاد جسم به جرم $m$ روی سطح شیب‌دار زبر با زاویهٔ $\theta$. انتخاب محور $x$ موازی سطح و محور $y$ عمود بر آن، وزن $mg$ را به دو مؤلفهٔ $mg\sin\theta$ و $mg\cos\theta$ تجزیه می‌کند و معادلهٔ عمودی را به $N = mg\cos\theta$ ساده می‌سازد.

### 7.8 Worked Micro-Check (`> [!EXAMPLE]` → `.callout-example`)
- **Purpose:** Demonstrates a complete, exam-speed numerical application (3 short steps) showing formula selection, unit substitution, and a quick sanity check.
- **Required parts:** Concise problem statement (1–2 lines with explicit numerical data), 3 numbered run-in steps, and a clearly marked final answer with SI units.
- **Optional parts:** 1-line sanity or limiting-case check (e.g., checking mass cancellation or units).
- **When NOT to use:** Do not write multi-page worked solutions here (that is `chalk`'s job) and never attach a proof tombstone (`∎`).
- **Persian sample:**
  > **نمونهٔ عددی سریع · لغزش روی سطح شیب‌دار زبر**
  > جسمی به جرم $m = 4.0\text{ kg}$ از حال سکون از بالای سطح شیب‌داری به طول $L = 5.0\text{ m}$، زاویهٔ $\theta = 30^\circ$ و ضریب اصطکاک جنبشی $\mu_k = 0.20$ رها می‌شود ($g = 9.8\text{ m/s}^2$). تندی آن در پایین سطح چقدر است؟
  > **۱. نیروی عمودی و اصطکاک:** $N = mg\cos 30^\circ \approx 33.95\text{ N}$ و $f_k = \mu_k N \approx 6.79\text{ N}$.
  > **۲. تراز کار و انرژی (۳.۵):** با ارتفاع $h = L\sin 30^\circ = 2.5\text{ m}$ داریم $K_2 = mgh - f_k L = 98.0 - 33.95 = 64.05\text{ J}$.
  > **۳. تندی نهایی و کنترل یکا:** $v = \sqrt{2K_2/m} = \sqrt{32.025} \approx 5.66\text{ m/s}$ (یکا: $\sqrt{\text{J/kg}} = \text{m/s}$؛ مستقل از جرم $m$).

### 7.9 Compact Numerical Verification (`<pre><code>` — Optional)
- **Purpose:** Provides an optional 4–8 line self-contained numerical check for STEM/CS revision sheets where readers verify a formula or constant programmatically.
- **Required parts:** 1-line lead-in explaining what is verified, and an isolated LTR code block with the expected numeric output in a comment.
- **Optional parts:** Language label.
- **When NOT to use:** Omit entirely in pure humanities or non-computational sheets; never include multi-file boilerplate, imports bloat, or DBA scripts.
- **Persian sample:**
  > برای راستی‌آزمایی تندی نهایی از هر دو روش انرژی و قانون دوم نیوتن:
  > ```python
  > import math
  > g, L, theta, mu_k = 9.8, 5.0, math.radians(30), 0.20
  > v_energy = math.sqrt(2 * g * L * (math.sin(theta) - mu_k * math.cos(theta)))
  > # v_energy = 5.659 m/s  (matches 5.66 m/s)
  > ```

### 7.10 Source Citation Tag (`[Source: ...]` → `.source-tag`)
- **Purpose:** Links a formula group, constant, or convention to its canonical textbook chapter or syllabus section.
- **Required parts:** Compact textbook/syllabus reference in brackets.
- **Optional parts:** Chapter or equation number.
- **When NOT to use:** Do not repeat on every formula line; place once per section or core definition/table.
- **Persian sample:**
  > ...در دستگاه لخت برقرار است [Source: هالیدی و رزنیک، فصل ۵].

### 7.11 60-Second Recap (`> [!SUMMARY]` → `.callout-summary`)
- **Purpose:** Gives a final pre-exam mental checklist of 3–4 non-negotiable invariants (units, sign conventions, domain limits, method choice).
- **Required parts:** Title (`مرور ۶۰ ثانیه‌ای پیش از آزمون` / `60-Second Pre-Exam Recap`) and 3–4 crisp single-sentence bullets.
- **Optional parts:** Pointer to the next unit's revision sheet.
- **When NOT to use:** Do not introduce new formulas or turn it into a software *"NEXT STEP"* prompt.
- **Persian sample:**
  > **مرور ۶۰ ثانیه‌ای پیش از آزمون**
  > - پیش از جای‌گذاری در رابطه‌های ۱.۱ تا ۱.۴ مطمئن شوید شتاب ثابت است؛ در غیر این صورت از نمودار یا قضیهٔ کار و انرژی استفاده کنید.
  > - در مسائل اصطکاک ایستایی، ابتدا $f_{s,\max} = \mu_s N$ را بسنجید و هرگز بدون بررسی آستانهٔ لغزش آن را برابر $f_s$ قرار ندهید.
  > - همواره یکای پاسخ نهایی و رفتار حدی آن (مثلاً $\theta = 0^\circ$ یا $\mu_k = 0$) را در ۵ ثانیه کنترل کنید.

### 7.12 Rapid Self-Check Drills (`.exercises` + compact verification key)
- **Purpose:** Lets the student test formula selection and exam-trap reflexes in under three minutes without switching to a separate workbook.
- **Required parts:** 3–4 short diagnostic prompts (1–2 lines each) and a compact inline/bottom **کلید کنترل سریع** (*Quick Check Key*) citing the exact formula code and numerical/conceptual answer.
- **Optional parts:** Estimated time (e.g., *پاسخ در زیر ۱ دقیقه*).
- **When NOT to use:** Do not add blank answer pads (`:::answer`) or long multi-part homework problems (use `sketch` or `chalk` for full problem sets).
- **Persian sample:**
  > **۱.** خودرویی با شتاب ثابت از تندی $20\text{ m/s}$ در مسافت $50\text{ m}$ متوقف می‌شود و زمان داده نشده است. کدام رابطهٔ سینماتیکی مستقیم به شتاب می‌رسد و مقدار $a$ چند است؟
  > *کلید:* رابطهٔ (۱.۳) ← $a = -4.0\text{ m/s}^2$.

---

## 8. Cut Components & `export_document.py` Compatibility

To eliminate every trace of AI/SaaS slop while keeping full compatibility with Lumi's Markdown pipeline:

| Legacy / Other-Template Block | Editorial Status in `spark` | Compatibility Rule |
|---|---|---|
| `.edge-index-bar` (web nav pill bar) | **Removed.** Redundant with numbered `H2` headings and useless in print. | Not used in `spark`. |
| `.status-chip` (`pass`/`warn`/`fail`) | **Removed.** SaaS dashboard chrome; replaced by crisp plain-text table cells. | Not used in `spark`. |
| `.doc-badge` & uppercase callout tags (`FORMULA`, `CRITICAL LIMIT`, `NEXT STEP`) | **Removed.** Replaced by clean typographic titles and formula codes (`۱.۱`, `۲.۱`). | Not used in `spark`. |
| `.sheet-bluf` & `.exec-strip` | **Removed.** Eliminates 3-band stacked headers and bespoke SQL widgets. | Conventions live inside `.doc-header`. |
| `task-list` (`- [ ]` / `- [x]`) | **Cut from standard `spark` sheets.** Replaces dev pre-deploy checklists with `callout-summary` and `.exercises`. | If emitted by `export_document.py`, render as a quiet, unembellished list with no interactive/disabled form chrome. |
| `answer-box` (`:::answer`) | **Cut from standard `spark` sheets.** Belongs to `sketch` and `chalk`. | If emitted by `export_document.py`, render as a minimal plain frame. |
| `.proof` & `.margin-note` | **Cut.** Long proofs and scholarly scholia belong to `folio`. | Not used in `spark`. |

---

## 9. Parallel Sample Sheets

Both parallel sample files share the exact same unit structure (`۰۱`–`۰۵` / `01`–`05`), formula numbering (`۱.۱`–`۳.۶` / `1.1`–`3.6`), tables, inclined-plane schematic specification, worked micro-check, numerical verification snippet, 60-second recap, and rapid self-check drills:

- Persian (RTL primary): [`sample-content.fa.md`](./sample-content.fa.md)
- English (LTR twin): [`sample-content.en.md`](./sample-content.en.md)
