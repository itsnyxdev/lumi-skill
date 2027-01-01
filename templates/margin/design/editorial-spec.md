# `margin` — Editorial Specification

**Booklet type:** Active-recall Cornell study sheet and lecture-note booklet (*برگهٔ یادگیری فعال و یادداشت‌برداری کرنل*).
**Primary language direction:** Persian (RTL) first, with full structural parity for English (LTR), Arabic, and bilingual STEM/technical study notes.

---

## 1. Audit of the Previous `margin` Edition (Editorial, Pedagogical & Print Flaws Removed)

An editorial and functional audit of the previous `templates/margin/` (`DESIGN.md`, `template.css`, `sample.html`, `style-guide.html`) identified seven defects that undermined its core purpose as an active-learning and note-taking booklet:

1. **The dark solid cue slab destroys handwriting, annotation, and B&W photocopying.** Filling the entire ~29% cue column with a heavy dark solid background makes it impossible for a student to write margin annotations, star difficult prompts, or add exam flags on paper. In colour print it wastes substantial toner/ink; on a black-and-white classroom photocopier it degrades into a muddy dark slab that obscures cue text. A Cornell cue margin must remain an open, writable, photocopy-safe workspace.
2. **Corporate-memo and SaaS-UI jargon in the header.** The previous header stacked boxed pill badges (`BIO 201 · Active-Recall Sheet`, `Lecture 09`) and opened with a corporate-briefing `Bottom line:` (`.doc-bluf`) line. Active-recall study sheets should open with plain typographic session metadata and an **Essential Question** (*پرسش محوری جلسه*) that frames what the learner must be able to recall—not an executive summary or SaaS pills.
3. **Cue headings spoil the answers.** Every `.cornell-cue h2` was written as a blog-style assertion sentence (e.g., *"Electron transport pumps protons rather than making ATP"*, *"ATP synthase converts proton flow into 26–28 ATP"*). When a student folds the sheet to hide the notes and self-test from the cues, assertion headings give away the core takeaway before the student attempts retrieval. Cue headings must be concise, **non-spoiling topic anchors** paired with sharp recall questions.
4. **Severely truncated, second-class Persian (RTL) sample.** In `sample.html`, the Persian view (`#view-fa`) was half-baked compared to English: it dropped the tip callout, dropped the formula block, omitted the SVG figure completely, stripped two columns and a row from the comparison table (even introducing a factual error by merging pyruvate oxidation's `2 CO₂` into the citric acid cycle row), cut the summary to one instruction sentence, and mixed Latin numerals into Persian prose and tables. The style guide had no real Persian counterpart beyond a two-line callout.
5. **Missing components in the sample.** Although `margin` supports worked examples, code snippets, write-in recall boxes, and self-check task lists, none of them appeared in `sample.html`, leaving key active-learning mechanics untested in print and PDF.
6. **Weak end-of-session active-recall scaffolding.** The bottom `.cornell-summary` block gave the student a passive summary paragraph and a single generic instruction to read the cues aloud, without a structured **Write-In Recall Prompt** (`answer-box`) or a concrete **Mastery Self-Check** (`task-list`) with spaced-review checkpoints.
7. **Blurred callout boundaries.** Inside the notes column, `callout-note`, `callout-tip`, `callout-example`, `callout-warning`, and `blockquote` lacked clear editorial rules governing when each should be used—and when to avoid stacking boxes inside a narrow notes column.

---

## 2. Reader, Reading Situation & Template Differentiation

- **Reader:** High-school students (including entrance-exam / *konkoor* preparation), university undergraduates, and adult learners studying structured STEM, computer science, biology, economics, or theory-heavy courses.
- **Reading situation:** Two-phase active study across colour print, black-and-white classroom photocopies, tablet PDF (with stylus annotation), and phone PDF:
  1. **Capture & comprehension phase:** Reading or recording structured lecture notes in the wide notes column while pairing each concept chunk with recall questions in the cue column—or printing in **blank-cue class mode** so students author their own cues by hand after class.
  2. **Fold-to-test & spaced-review phase:** Folding a printed A4 sheet along the vertical seam (or covering the notes column on screen) so only the cue column is visible, retrieving answers from memory, annotating weak cues in the margin, and verifying mastery at the end of the session.
- **Position in the 6-template Lumi suite:**
  - `breeze`: Screen-first conceptual and technical brief (single-column linear reading).
  - `folio`: Formal academic textbook and monograph chapter (linear scholarly exposition, theorems, proofs, scholia).
  - **`margin` (this template)**: Active-learning and Cornell note-taking sheet (two-column cue + notes pairing, writable light cue margin, fold-to-test workflow, blank-cue class mode, end-of-session synthesis and retrieval check).
  - `sketch`: Engineering drawing and practice workbook (ISO title block, lined/grid/blank drawing pads, perforated answer key).
  - `spark`: Quick review and two-column dense formula cheatsheet (engineered for two A4 sides).
  - `chalk`: Monochrome photocopiable worked-problem sheets (paired reasoning and calculation steps, one problem per sheet).

---

## 3. Page Types & Structural Sequence

A `margin` booklet is composed of up to four page types. Single-lecture handouts start directly at the Session Header; multi-lecture course binders prepend a Cover / Session Index.

| # | Page Type | When Included | Required Elements | Optional Elements |
|---|---|---|---|---|
| 1 | **Cover / Session Index** | Multi-session course binder (4+ sessions) | Course title, instructor/term, numbered session index with titles and page numbers | Essential question per session, spaced-review log |
| 2 | **Session Header** *(top of Page 1)* | Every session | Canonical `H1` session title, **Essential Question**, compact plain metadata line (course, session number, date, source reading) | Brief `.cornell-intro` orientation (2–3 sentences setting prerequisites or notation before Row 01) |
| 3 | **Active-Recall Cornell Body** | Core multi-page flow (2–4 pages per session) | Column header bar (`.cornell-fold-bar`) with fold-to-test instruction; sequential `.cornell-row` units pairing a writable Cue Cell (`.cornell-cue`) with a Notes Cell (`.cornell-notes`) | Blank-Cue Class Mode (`.is-blank-cues`) replacing printed cue prompts with ruled writing lines for live note-taking |
| 4 | **End-of-Session Synthesis & Self-Check** | Closing section of every session | **Session Synthesis** (`.cornell-summary`) connecting the rows into one mental model; **Write-In Recall Prompt** (`.answer-box`) for active paraphrase or transfer; **Mastery Self-Check** (`.task-list`) with 3–5 concrete retrieval checkpoints | Spaced-review dates (`۲۴ ساعت` / `۷ روز` · `24h` / `7d`) |

---

## 4. Heading Hierarchy & Explanation–Practice Rhythm

### Heading Levels (Strictly 3 Levels Inside a Session)

- **`H1` — Session Title (once per session):** A clear, canonical topic title naming the session's subject (e.g., *الگوریتم دایکسترا و کوتاه‌ترین مسیر در گراف‌های وزن‌دار* / *Dijkstra's Algorithm and Shortest Paths in Weighted Graphs*). Never an assertion sentence that gives away the recall answers.
- **`H2` — Cue Topic Anchor (once per `.cornell-row`):** Rendered inside `.cornell-cue` (and mapped automatically from Markdown `##` by `export_document.py`). Strictly a concise **non-spoiling noun phrase** (2–5 words, e.g., *آزادسازی یال*, *نقص وزن‌های منفی*) paired with a tabular row index (`۰۱`–`۰۵` / `01`–`05`).
- **`H3` — Notes Sub-Anchor (sparingly inside `.cornell-notes`):** Used only when a single row's notes genuinely divide into two brief sub-steps; prefer short paragraphs and labelled components over deep nesting.
- **`H4`–`H6`:** Disallowed. Use bold run-in lead-ins at the start of a paragraph (e.g., **گام ۱.**) instead.

### Rhythm Between Explanation and Active Practice

Active learning depends on tight coupling between small explanation chunks and immediate retrieval triggers:

1. **Chunk size:** Each `.cornell-row` covers **one coherent idea** (roughly 120–240 words in the notes cell, paired with 2–3 recall questions in the cue cell). Long rows must flow naturally across page breaks rather than forcing giant blank gaps.
2. **One-to-one cue alignment:** Every recall question in `.cornell-cue` must be answerable directly from its paired `.cornell-notes` cell. Never place a question in Row 02 whose answer only appears in Row 04.
3. **Inside a notes cell:** Lead with 1–2 concise paragraphs of explanation, then ground the idea with **at most two** structured blocks (e.g., a formula + worked example, or a definition + pitfall, or a diagram + table). If a topic needs more blocks, split it into a second `.cornell-row` with its own recall cues.
4. **End-of-session consolidation:** Do not scatter write-in answer boxes or checklists inside every row (that belongs to `sketch`). Instead, keep the body focused on **fold-to-test** retrieval, then consolidate active production at the bottom of the session with **Synthesis → Write-In Recall Prompt → Mastery Self-Check**.
5. **Writable cue margin rule:** The cue column must remain open, light-surfaced, and photocopy-safe so learners can hand-annotate stars, checkmarks, or follow-up questions in the margin next to printed cues—or write all cues from scratch in Blank-Cue Class Mode.

---

## 5. Component Inventory & Editorial Rules

Every component below has **one distinct pedagogical job** and maps cleanly to Lumi's Markdown exporter (`scripts/export_document.py`).

### 5.1 Session Header & Essential Question (`.doc-header`)
- **Purpose:** Identifies the study session, names its primary source, and states the single **Essential Question** that the learner should be able to answer from memory after studying.
- **Required parts:** Canonical `H1` session title, Essential Question (1–2 sentences), and compact plain metadata line (course, session number, date, reading/source).
- **Optional parts:** Brief `.cornell-intro` orientation block (2–3 sentences defining notation or prerequisites before Row 01).
- **When NOT to use:** Never attach pill-badge clusters, reading-time chips, or executive-memo `BLUF` summaries to the header.
- **Persian sample:**
  > **الگوریتم دایکسترا و کوتاه‌ترین مسیر در گراف‌های وزن‌دار**
  > **پرسش محوری جلسه:** الگوریتم دایکسترا چگونه با انتخاب حریصانهٔ نزدیک‌ترین رأسِ تثبیت‌نشده، کوتاه‌ترین مسیر از یک مبدأ را به همهٔ رأس‌ها می‌یابد و چرا وجود حتی یک یال با وزن منفی این تضمین را از بین می‌برد؟
  > درس: طراحی الگوریتم‌ها · جلسهٔ ۰۷ · تاریخ: ۱۸ آبان ۱۴۰۵ · منبع: CLRS، ویرایش چهارم، فصل ۲۲ (صص. ۶۲۰–۶۲۷)

### 5.2 Fold-to-Test Column Bar (`.cornell-fold-bar`)
- **Purpose:** Labels the two functional zones (`پرسش‌های یادآوری` / `یادداشت‌های درس`) and marks the vertical seam where the printed page is folded for self-testing.
- **Required parts:** Cue column label, Notes column label, and concise fold-to-test cue (`برای خودآزمایی از روی خط‌چین تا بزنید` / `Fold along seam to hide notes and self-test`).
- **Optional parts:** None.
- **When NOT to use:** Omit on narrow single-column phone layouts where folding is not applicable; never repeat inside every row.
- **Persian sample:**
  > **پرسش‌های یادآوری** | **یادداشت‌های درس** — *برای خودآزمایی از روی خط‌چین تا بزنید*

### 5.3 Cue Cell & Recall Questions (`.cornell-cue`, plus `.is-blank-cues` Class Mode)
- **Purpose:** Drives active recall by pairing each notes chunk with a non-spoiling topic anchor and 2–3 targeted retrieval questions, while preserving clean writing space for handwritten marks and follow-up cues.
- **Required parts:** Tabular row index (`۰۱`, `۰۲`, ...), non-spoiling `H2` topic anchor (2–5 words), and 2–3 specific recall questions (`.cue-questions`) in filled study mode—or ruled write-in lines in Blank-Cue Class Mode (`.is-blank-cues`).
- **Optional parts:** Small handwritten check/star margin space next to each question.
- **When NOT to use:** Never write full-sentence spoilers as `H2` cue headings, never pack keyword pill clouds into the cue column, and never include more than 4 questions in a single row.
- **Persian sample:**
  > **۰۱ · مسئله و آزادسازی یال**
  > - پیش‌شرط اصلی روی وزن یال‌ها در الگوریتم دایکسترا چیست؟
  > - عمل «آزادسازی یال» چه زمانی مقدار $d[v]$ را به‌روزرسانی می‌کند؟
  > - مقدار اولیهٔ $d[v]$ و $\pi[v]$ برای مبدأ و سایر رأس‌ها چگونه تنظیم می‌شود؟

### 5.4 Notes Prose & Key-Term Highlight (`.cornell-notes`, `<mark>` / `==...==`)
- **Purpose:** Delivers clear, concise lecture explanation in short scannable paragraphs and focused lists, highlighting only the 1–2 load-bearing phrases per row that anchor memory.
- **Required parts:** Connected explanatory paragraphs (2–4 sentences each) directly answering the paired cue questions.
- **Optional parts:** Compact bullet/numbered lists for sequential mechanisms, bold first-mention terms, and restrained highlights (`==...==`).
- **When NOT to use:** Do not dump wall-of-text paragraphs (>6 lines) or highlight whole sentences; over-highlighting destroys visual scanning.
- **Persian sample:**
  > در مسئلهٔ کوتاه‌ترین مسیر تک‌مبدأیی، گراف وزن‌دار $G = (V, E)$ با تابع وزن نامنفی $w(u, v) \ge 0$ و رأس مبدأ $s$ داده شده است. هدف یافتن ==کمترین مجموع وزن مسیر== از $s$ به هر رأس دسترس‌پذیر $v \in V$ است. الگوریتم برای هر رأس، برآورد فاصلهٔ $d[v]$ و پدرِ مسیر $\pi[v]$ را نگه می‌دارد و در آغاز $d[s] = 0$ و برای سایر رأس‌ها $d[v] = \infty$ قرار می‌دهد [منبع: CLRS، §۲۲.۱].

### 5.5 Core Definition / Invariant (`> [!NOTE]` → `.callout-note`)
- **Purpose:** Isolates a formal definition, rule, or algorithmic invariant that the learner must recall verbatim or with precision.
- **Required parts:** Short labelled title (`تعریف · ...` or `ناوردای اصلی · ...`) and a tight 1–3 sentence statement.
- **Optional parts:** Inline formula and source tag.
- **When NOT to use:** Do not use for study tricks (use Memory Heuristic) or common errors (use Common Pitfall).
- **Persian sample:**
  > **ناوردای اصلی · خاصیت تثبیت حریصانه**
  > هرگاه تمام وزن یال‌ها نامنفی باشند ($w \ge 0$)، در لحظه‌ای که رأس $u$ با کمترین مقدار $d[u]$ از مجموعهٔ رأس‌های بررسی‌نشده بیرون کشیده می‌شود، مقدار $d[u]$ دقیقاً برابر با ==کوتاه‌ترین فاصلهٔ واقعی $\delta(s, u)$== است و دیگر هرگز کاهش نمی‌یابد [منبع: CLRS، قضیهٔ ۲۲.۶].

### 5.6 Memory / Study Heuristic (`> [!TIP]` → `.callout-tip`)
- **Purpose:** Gives the learner a mental shortcut, decision rule, or recall mnemonic that speeds up retrieval during exams or coding.
- **Required parts:** Short labelled title (`قاعدهٔ یادآوری · ...` or `نکتهٔ کاربردی · ...`) and 1–2 crisp sentences.
- **Optional parts:** Compact symbolic arrow chain or quick rule-of-thumb.
- **When NOT to use:** Do not use for formal definitions (use Core Definition) or failure warnings (use Common Pitfall).
- **Persian sample:**
  > **قاعدهٔ یادآوری · صف معمولی یا صف اولویت؟**
  > اگر همهٔ یال‌ها هم‌وزن باشند (وزن ۱)، جست‌وجوی اول‌سطح (`BFS`) با صف معمولی کافی است و زمان $O(V + E)$ دارد؛ اما به محض تفاوت وزن یال‌ها، باید صف معمولی را با **صف اولویت کمینه** جایگزین کرد تا به دایکسترا برسیم.

### 5.7 Common Pitfall / Misconception (`> [!WARNING]` → `.callout-warning`)
- **Purpose:** Flags a high-frequency exam trap or conceptual bug, stating both the wrong assumption and the exact reason it fails.
- **Required parts:** Clear labelled title (`دام رایج · ...`) and a concise explanation of the failure mode (ideally with a minimal counterexample).
- **Optional parts:** Source tag.
- **When NOT to use:** Never use for routine reminders or administrative instructions.
- **Persian sample:**
  > **دام رایج · وجود حتی یک یال با وزن منفی دایکسترا را می‌شکند**
  > اگر یال‌های $S \to A$ با وزن $4$، $S \to B$ با وزن $5$ و $B \to A$ با وزن $-3$ داشته باشیم، دایکسترا ابتدا رأس $A$ را با فاصلهٔ $4$ تثبیت می‌کند و دیگر پس از بررسی $B$ مسیر کوتاه‌تر $S \to B \to A$ به طول $2$ را اصلاح نمی‌کند. در حضور وزن منفی باید از **بلمن–فورد** استفاده کرد [منبع: CLRS، §۲۲.۳].

### 5.8 Worked Example (`> [!EXAMPLE]` → `.callout-example`)
- **Purpose:** Walks through one concrete, step-by-step trace or calculation inside the notes column so the learner sees how the rule executes on real numbers.
- **Required parts:** Labelled title (`مثال حل‌شده · ...`), explicit input, numbered or bold-labelled steps, and final evaluated result.
- **Optional parts:** Reference to an adjacent figure or formula.
- **When NOT to use:** Do not use for unworked student exercises (use Write-In Recall Prompt) or full formal proofs (which belong in `folio`).
- **Persian sample:**
  > **مثال حل‌شده · ردیابی گام‌به‌گام روی گراف شکل ۱**
  > **گام ۱ (مبدأ $S$).** با $d[S] = 0$ رأس $S$ تثبیت می‌شود و آزادسازی یال‌های خروجی می‌دهد: $d[A] = 4$ و $d[B] = 2$.
  > **گام ۲ (انتخاب $B$).** چون $d[B] = 2 < d[A] = 4$ است، رأس $B$ بیرون کشیده می‌شود. آزادسازی $B \to A$ مقدار $2 + 1 = 3 < 4$ را می‌دهد؛ پس $d[A] = 3$ و $\pi[A] = B$ به‌روزرسانی می‌شود، و $d[C] = 2 + 5 = 7$.
  > **گام ۳ (انتخاب $A$ و $C$).** از $A$ داریم $d[C] = \min(7, 3 + 2) = 5$ و $d[T] = 3 + 8 = 11$. سپس از $C$ داریم $d[T] = \min(11, 5 + 1) = 6$. کوتاه‌ترین مسیر نهایی $S \to B \to A \to C \to T$ با وزن کل **۶** است.

### 5.9 Formula Block (`> [!FORMULA]` → `.callout-formula`)
- **Purpose:** Displays a key mathematical relation, update rule, or complexity bound cleanly isolated as LTR inside RTL or LTR notes.
- **Required parts:** Short label (`رابطهٔ آزادسازی یال` / `پیچیدگی زمانی`), isolated LTR formula expression, and a one-line symbol/condition caption.
- **Optional parts:** Parameter bounds or units.
- **When NOT to use:** Do not box trivial arithmetic substitutions; keep inline math inline.
- **Persian sample:**
  > **رابطهٔ آزادسازی یال (Edge Relaxation)**
  > `if d[u] + w(u, v) < d[v]:  d[v] = d[u] + w(u, v),  π[v] = u`
  > در این رابطه $d[u]$ کوتاه‌ترین برآورد کنونی از مبدأ تا $u$، $w(u, v) \ge 0$ وزن یال جهت‌دار $(u, v)$ و $\pi[v]$ رأس پیشین در مسیر بهینه است.

### 5.10 Code / Algorithm Snippet (`<pre><code>`)
- **Purpose:** Presents a compact, idiomatic, isolated-LTR implementation (typically 8–16 lines) that bridges the abstract rule to working code.
- **Required parts:** One-sentence lead-in naming what the snippet implements, isolated LTR code block, and brief inline comments for non-obvious lines (such as lazy deletion).
- **Optional parts:** Expected output or complexity note.
- **When NOT to use:** Do not include boilerplate imports, CLI harnesses, or multi-page listings inside a Cornell notes cell.
- **Persian sample:**
  > پیاده‌سازی زیر با کمک هرم کمینه (`heapq`) در پایتون و روش **حذف تنبل** (نادیده گرفتن ورودی‌های قدیمی صف) الگوریتم را در زمان $O((V + E)\log V)$ اجرا می‌کند:
  > ```python
  > import heapq
  >
  > def dijkstra(graph, start):
  >     dist = {v: float("inf") for v in graph}
  >     dist[start] = 0
  >     pq = [(0, start)]
  >     while pq:
  >         d, u = heapq.heappop(pq)
  >         if d > dist[u]:          # skip stale heap entry
  >             continue
  >         for v, w in graph[u]:
  >             if d + w < dist[v]:
  >                 dist[v] = d + w
  >                 heapq.heappush(pq, (dist[v], v))
  >     return dist
  > ```

### 5.11 Compact Diagram / Figure (`<figure>` + `<figcaption>`)
- **Purpose:** Visualizes a structure, state transition, or quantitative comparison inside the notes column so the learner can picture the mechanism during recall.
- **Required parts:** Clean vector diagram sized cleanly for the ~70% notes column, numbered caption (`شکل ۱. ...`) stating the main takeaway, and accessible `<title>`/`<desc>`.
- **Optional parts:** Source attribution in the caption.
- **When NOT to use:** Do not include decorative graphics or wide multi-panel charts that force microscopic labels inside the notes column.
- **Persian sample:**
  > **شکل ۱.** گراف وزن‌دار جهت‌دار با ۵ رأس (`S, A, B, C, T`). مسیر کوتاه‌تر $S \to B \to A \to C \to T$ با وزن کل ۶، از مسیر مستقیم‌تر $S \to A \to T$ با وزن ۱۲ کم‌هزینه‌تر است، هرچند تعداد یال بیشتری دارد.

### 5.12 Comparison Table (`<table>` + `<caption>`)
- **Purpose:** Contrasts 3–5 related methods, cases, or implementations across clear dimensions for rapid exam differentiation.
- **Required parts:** Numbered caption (`جدول ۱. ...`), explicit column headers (`<th scope="col">`), and compact cell values (4–5 columns max so the table fits comfortably inside the notes column without cramping).
- **Optional parts:** Brief footnote line below the table for edge cases.
- **When NOT to use:** Do not use for 2-item lists or wide 7+ column spreadsheets; split or simplify instead.
- **Persian sample:**
  > **جدول ۱.** مقایسهٔ الگوریتم‌های کوتاه‌ترین مسیر تک‌مبدأیی و ساختارهای دادهٔ صف اولویت.
  > | الگوریتم / ساختار | وزن منفی؟ | پیچیدگی زمانی | کاربرد بهینه |
  > |---|---|---|---|
  > | `BFS` (صف معمولی) | خیر (هم‌وزن) | $O(V + E)$ | گراف‌های بدون وزن |
  > | دایکسترا (آرایه) | خیر ($w \ge 0$) | $O(V^2)$ | گراف‌های چگال ($E \approx V^2$) |
  > | دایکسترا (هرم دودویی) | خیر ($w \ge 0$) | $O((V + E)\log V)$ | گراف‌های تُنُک و کاربردهای رایج |
  > | بلمن–فورد | بله (تشخیص دور منفی) | $O(VE)$ | وجود یال با وزن منفی |

### 5.13 Source Citation Tag (`[Source: ...]` → `.source-tag`)
- **Purpose:** Links a definition, theorem, table, or pitfall back to the exact textbook chapter, slide, or page so the learner can verify details during revision.
- **Required parts:** Short source name and section/page reference inside brackets.
- **Optional parts:** Edition or lecture number.
- **When NOT to use:** Do not tag every sentence; place once per formal claim, table, or figure.
- **Persian sample:**
  > ...که در گراف‌های تُنُک با هرم دودویی به زمان $O((V + E)\log V)$ می‌رسد [منبع: CLRS، §۲۲.۳، ص. ۶۲۵].

### 5.14 Session Synthesis (`> [!SUMMARY]` → `.cornell-summary`)
- **Purpose:** Closes the Cornell grid by weaving all rows into one 3–4 sentence mental model—answering the session's Essential Question in unified form.
- **Required parts:** Section title (`جمع‌بندی جلسه` / `Session Synthesis`) and 3–4 concise synthesis sentences (or bullets) linking the session's rows.
- **Optional parts:** Session reference label (`جلسهٔ ۰۷`).
- **When NOT to use:** Never introduce new formulas, new definitions, or unmentioned edge cases in the synthesis.
- **Persian sample:**
  > **جمع‌بندی جلسه**
  > الگوریتم دایکسترا با نگهداری برآورد فاصلهٔ $d[v]$ و انتخاب حریصانهٔ کمترین رأس تثبیت‌نشده از صف اولویت، در هر گام کوتاه‌ترین مسیر یک رأس را قطعی می‌کند و با آزادسازی یال‌های خروجی آن، مسیر همسایگانش را بهبود می‌دهد. این تضمین کاملاً به نامنفی بودن وزن یال‌ها ($w \ge 0$) وابسته است؛ بنابراین در گراف‌های بدون وزن از `BFS`، در گراف‌های نامنفی تُنُک از دایکسترا با هرم دودویی، و در حضور وزن منفی از بلمن–فورد استفاده می‌کنیم.

### 5.15 Write-In Recall Prompt (`:::answer-sm` / `:::answer` → `.answer-box`)
- **Purpose:** Forces active retrieval *on paper* at the end of the session by asking the learner to explain a core mechanism in their own words or trace one short transfer case without looking back at the notes.
- **Required parts:** One focused prompt (2 lines max) followed by a compact ruled writing box (`:::answer-sm` for 2–3 lines, `:::answer` for 4–5 lines).
- **Optional parts:** Hint pointing to the row index to check afterwards (`پس از نوشتن با ردیف ۰۴ مقایسه کنید`).
- **When NOT to use:** Do not place blank answer boxes inside every Cornell row or turn `margin` into a multi-page problem workbook (use `sketch` or `chalk` for that).
- **Persian sample:**
  > **تمرین یادآوری نوشتاری (بدون نگاه کردن به یادداشت‌ها):**
  > چرا در پیاده‌سازی دایکسترا با `heapq` خط `if d > dist[u]: continue` لازم است و اگر آن را حذف کنیم چه تأثیری روی درستی و زمان اجرا می‌گذارد؟ *(پس از نوشتن با ردیف ۰۳ مقایسه کنید.)*
  > :::answer

### 5.16 Mastery Self-Check (`- [ ]` → `.task-list`)
- **Purpose:** Gives the learner concrete, binary "I can..." retrieval checkpoints to tick off after folding the sheet and testing themselves—plus a brief spaced-review tracker.
- **Required parts:** 3–5 specific action-verb checkpoints (`- [ ] می‌توانم ...`) directly tied to the session's cues.
- **Optional parts:** Final two checkboxes for spaced repetition (`مرور ۲۴ ساعته` / `مرور ۷ روزه`).
- **When NOT to use:** Never use disabled-state SaaS checkboxes or vague goals like *"Read the notes again"*; every item must test active recall.
- **Persian sample:**
  > **خودآزمایی پایان جلسه**
  > - [ ] برگه را از روی خط‌چین تا زدم و به همهٔ پرسش‌های ستون یادآوری بدون نگاه کردن پاسخ دادم.
  > - [ ] می‌توانم با یک گراف سه‌رأسی نشان دهم چرا وزن منفی ناوردای تثبیت حریصانه را می‌شکند.
  > - [ ] می‌توانم پیچیدگی دایکسترا را با آرایه در برابر هرم دودویی مقایسه کرده و شرط انتخاب هرکدام را بگویم.
  > - [ ] مرور ۲۴ ساعته (پاسخ شفاهی از روی ستون یادآوری) · مرور ۷ روزه (بازنویسی شبه‌کد بدون منبع).

---

## 6. Cut Components & `export_document.py` Compatibility

To keep `margin` focused, calm, and unmistakably built for active recall while staying 100% compatible with `scripts/export_document.py`:

| Element / Legacy Feature | Editorial Decision in `margin` | Compatibility Rule |
|---|---|---|
| Solid dark cue slab | **Removed.** Breaks handwriting, annotation, and B&W photocopying. | `.cornell-cue` stays structurally intact; visual treatment shifts to a light, writable, photocopy-safe cue column (specified by Book/Graphic Designer). |
| Header pill badges (`.doc-badge` clusters) | **Removed from authored sessions.** Replaced by plain typographic metadata. | If emitted by `export_document.py` (`render_html`), render `.doc-badge` as a quiet, unboxed inline label rather than a heavy SaaS pill. |
| Corporate-memo `BLUF` (`.doc-bluf`) | **Replaced** by the **Essential Question** (*پرسش محوری جلسه*). | Legacy `.doc-bluf` hook may remain supported as an alias if needed, but all new content uses the Essential Question. |
| Keyword pill clouds in cues | **Permanently cut.** | Never emitted; cues contain only index, non-spoiling `H2` anchor, and 2–3 recall questions. |
| Automated Markdown Cornell grouping | **Fully preserved.** | `export_document.py` emits `.cornell-intro`, `.cornell-grid`, `.cornell-row`, `.cornell-cue` (`<h2>`), `.cornell-notes`, and `.cornell-summary` (`.cornell-summary-title`). Every hook remains intact. |
| Engineering grid/blank drawing pads & perforated answer keys | **Cut (belongs to `sketch`).** | `margin` uses only compact ruled `answer-box-sm` / `answer-box` for end-of-session recall prompts. |

---

## 7. Parallel Sample Lessons

Both parallel sample files share the exact same 5-row Cornell structure, Essential Question, formulas, worked example, Python snippet, diagram specification, comparison table, synthesis, write-in recall prompt, and mastery self-check:

- Persian (RTL primary): [`sample-content.fa.md`](./sample-content.fa.md)
- English (LTR twin): [`sample-content.en.md`](./sample-content.en.md)
