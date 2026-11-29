# Pharma Supply Chain Intelligence — 30-Minute Capstone Defense & Live Demo Script

**Program:** Digital Egypt Pioneers Initiative (DEPI) — Data Engineering Track  
**Deck:** `presentation/Pharma_Supply_Chain_Intelligence_DEPI_Presentation.pptx` (**16 Executive Slides**)  
**Team:** Mohamed Nasr (Member 1) · Ahmed Essam (Member 2) · Mayar Hany (Member 3) · Rawan Husseiny (Member 4)  
**Total Time:** **30:00 Minutes** (Slides 1–16 + Live Tool Checks + Full Interactive Demo)

> **Deck Alignment Note:** The 16-slide PowerPoint deck intentionally presents a clean executive narrative free of slide-level speaker labels, timings, raw filenames, or localhost URLs. **All speaker splits, timestamps, handoff lines, exact endpoints, and live demo steps live exclusively here** for seamless team rehearsal.

---

## 1. Master 30-Minute Time Budget Table

> **Stage Note on Slide Order (Slides 2 → 3 → 4):**  
> Slide 3 (*End-to-End Platform Architecture*) sits immediately after Slide 2 (*Why Pharmaceutical Supply Chains Need Better Intelligence*) so the committee sees the 5-stage system map upfront. **Ahmed Essam (Member 2)** steps in cleanly for a **1.5-minute big-picture architecture cameo** on Slide 3, then hands back to **Mohamed Nasr (Member 1)** for Slides 4–5 before taking over for Slides 6–10. Every speaker's exact speaking time totals strictly to their assigned budget below.

| Time Window | Duration | Presenter & Domain Role | Slides Covered | Live Tool Check / Demo Scope |
|---|---|---|---|---|
| **00:00 – 06:30** *(split: 00:00–02:15 & 03:45–08:00)* | **6.5 min** *(6m 30s)* | **Member 1: Mohamed Nasr**<br>*Data Ingestion & Orchestration* | **Slides 1, 2, 4, 5** | Quick **Apache Airflow 3.3.2 UI** check (`http://127.0.0.1:8088`) showing `pharma_supply_chain_ingestion` (3/3 tasks succeeded in `24s`) |
| **06:30 – 14:30** *(split: 02:15–03:45 & 08:00–14:30)* | **8.0 min** *(8m 00s)* | **Member 2: Ahmed Essam**<br>*Lakehouse Architecture & Quality* | **Slides 3, 6, 7, 8, 9, 10** | Quick **Databricks Unity Catalog & Serverless** live check (`workspace.default` 8 Delta tables & `silver_quarantine_records`) |
| **14:30 – 22:00** | **7.5 min** *(7m 30s)* | **Member 3: Mayar Hany**<br>*Hybrid RAG & AI Safety* | **Slides 11, 12** | Deep dive on 4-step Safety & Hybrid Retrieval, 35-term AR–EN Glossary, Gated Gemini + Offline Extractive Fallback & 12-Question Benchmark |
| **22:00 – 30:00** | **8.0 min** *(8m 00s)* | **Member 4: Rawan Husseiny**<br>*Backend API & Analytics Experience* | **Slides 13, 14, 15, 16 + Live Demo** | Full Live Interactive Demo on **FastAPI Swagger** (`http://127.0.0.1:8000/docs`) & **Streamlit** (`http://127.0.0.1:8501`) + Team Q&A Kickoff |
| **Total** | **30.0 min** | **All 4 DEPI Team Members** | **Slides 1 – 16** | **4 Live Surfaces + 5-Minute Choreography** |

### Rehearsal Pace Checkpoints (Clock Milestones)
- **02:15** — Mohamed finishes Slide 2 (Challenges, Goals & Core System Requirements); Ahmed steps up for Slide 3 (Architecture).
- **03:45** — Ahmed finishes Slide 3; hands back to Mohamed for Slides 4–5.
- **08:00** — Mohamed finishes Slide 5 + quick Airflow UI check; Ahmed takes over for Slides 6–10.
- **14:30** — Ahmed finishes Slide 10 (Recall Drivers); Mayar takes over for Slides 11–12.
- **22:00** — Mayar finishes Slide 12 (AI Benchmark); Rawan takes over for Slides 13–16 + Full Live Demo.
- **26:30** — Rawan finishes Slide 16's 3 summary/roadmap pillars and launches the live FastAPI + Streamlit interactive demo.
- **30:00** — Rawan returns briefly to Slide 16's Closing Banner (`Thank You — Questions & Live Demonstration`) and opens Committee Q&A.

---

## 2. Slide-by-Slide Script (Slides 1 through 16)

---

### Slide 1 — Pharma Supply Chain Intelligence (Cover)
- **Speaker:** Member 1 — Mohamed Nasr
- **Timestamp & Duration:** `00:00 – 00:45` *(45 seconds)*
- **On-Screen Visual Cues:**
  - Point to the top-left **DEPI + Project dual logo lockup**.
  - Gesture across the **4-member roster** and domain roles (`Data Ingestion & Orchestration`, `Lakehouse Architecture & Quality`, `Hybrid RAG & AI Safety`, `Backend API & Analytics Experience`).
- **Spoken Script (Egyptian Arabic + English Engineering Terms):**
  > "أهلاً وسهلاً بحضراتكم، السادة أعضاء لجنة التحكيم المحترمين. معكم فريق **Pharma Supply Chain Intelligence** من مبادرة رواد مصر الرقمية **DEPI — Data Engineering Track**.
  > النهارده هنستعرض مشروع التخرج بتاعنا، وهو منصة متكاملة بتربط بين **Supply-Chain Risk Lakehouse** مبني على **Databricks Serverless** و**Citation-Grounded Regulatory AI Assistant** ثنائي اللغة، بحيث نكشف مخاطر سلاسل إمداد الأدوية والاستدعاءات الدوائية بدقة، من غير أي هلوسة أو اختلاق بيانات.
  > الفريق مكون من أربعة مهندسين: أنا **محمد نصر** مسؤول عن **Data Ingestion & Orchestration**، معايا **أحمد عصام** مسؤول عن **Lakehouse Architecture & Quality**، **ميار هاني** مسؤولة عن **Hybrid RAG & AI Safety**، و**روان حسيني** مسؤولة عن **Backend API & Analytics Experience**."
- **Smooth Handoff Line:**
  > "خلونا نبدأ من Slide 2 عشان نشوف التحديات الحقيقية في سلاسل إمداد الأدوية، أهدافنا الهندسية، والمتطلبات الأساسية للسيستم."

---

### Slide 2 — Why Pharmaceutical Supply Chains Need Better Intelligence
- **Speaker:** Member 1 — Mohamed Nasr
- **Timestamp & Duration:** `00:45 – 02:15` *(1 minute 30 seconds)*
- **On-Screen Visual Cues:**
  - Sweep across the **3 Challenge → Engineering Goal row pairs**:
    1. *Hidden Single-Source Bottlenecks* → *Unified Risk Lakehouse*
    2. *Silent Data Loss in ETL* → *100% Row Accountability*
    3. *Dangerous AI Hallucinations* → *Citation-Only Regulatory AI*
  - Point to the bottom **Core System Requirements** strip (`Functional` & `Non-Functional`).
- **Spoken Script:**
  > "في Slide 2 بنلخص التلات مشاكل الأساسية اللي خلّتنا نبني السيستم ده، وإزاي قابلنا كل مشكلة بهدف هندسي محدد:
  > التحدي الأول هو **Hidden Single-Source Bottlenecks**: كتالوجات الأدوية في الـ FDA، وتقارير الاستدعاءات (**Recalls**)، وقائمة الأدوية الأساسية لمنظمة الصحة العالمية (**WHO EML**) موجودين في جزر منعزلة؛ فالحل كان بناء **Unified Risk Lakehouse** يربط بين المصنّعين وقائمة الـ WHO عشان يكشف فوراً الأدوية المعتمدة على مورد واحد.
  > التحدي التاني هو **Silent Data Loss in ETL**: في أنظمة التنظيف التقليدية، السجلات الناقصة بتتمسح في صمت من غير ما حد يعرف، وده يبوّظ حسابات المخاطر؛ فهدفنا كان **100% Row Accountability** عن طريق عزل أي صف غير مكتمل في طبقة **Quarantine** مستقلة بأكواد أسباب واضحة.
  > التحدي التالت هو **Dangerous AI Hallucinations**: لو سألت أي شات بوت عادي عن سعر دواء أو مخزون صيدلية أو علاج لحالة، بيألف إجابات خطيرة؛ عشان كده بنينا **Citation-Only Regulatory AI** يرد بأرقام الصفحات فقط ويرفض تلقائياً الأسعار والمخزون والاستشارات الطبية.
  > وتحت بنوثق الـ **Core System Requirements**: من الناحية الـ **Functional** سحب متوازي أوتوماتيكي، ربط مؤشرات الموردين والاستدعاءات، وشات AI ثنائي اللغة بالـ Citations؛ ومن الناحية الـ **Non-Functional** إعادة محاولات HTTP ذاتية، محاسبة 100% لكل صف، سرعة استجابة محلية في أجزاء من الثانية، وصفر هلوسة."
- **Smooth Handoff Line:**
  > "وعشان نشوف الصورة الكاملة للسيستم اللي بيحقق المتطلبات دي، هسيب الكلمة سريعاً لزميلي **أحمد عصام** يشرح لنا الـ **Platform Architecture** في Slide 3، وبعدها هرجع لكم بتفاصيل الـ Governance و**Airflow**."

---

### Slide 3 — End-to-End Platform Architecture
- **Speaker:** Member 2 — Ahmed Essam *(Big-Picture Architecture Cameo)*
- **Timestamp & Duration:** `02:15 – 03:45` *(1 minute 30 seconds)*
- **On-Screen Visual Cues:**
  - Trace left-to-right across the **5 clean stages**: `1. Official Sources` → `2. Orchestration` → `3. Cloud Lakehouse` → `4. Grounded AI` → `5. Analytics & Chat`.
  - Point to the bottom **Why This Stack?** callout box.
- **Spoken Script:**
  > "شكراً يا محمد. في Slide 3 بنشوف الـ **End-to-End Platform Architecture** متقسمة لخمس مراحل مترابطة بدون أي تعقيد:
  > 1) **Official Sources**: بنسحب من مصادر رسمية موثقة زي **U.S. FDA Drug Directory**، **FDA Recall Reports**، **WHO Essential List 2023**، **NIH RxNav**، ومرجع CSV إضافي.
  > 2) **Orchestration**: **Apache Airflow** بينفذ السحب بالتوازي مع **Exponential Backoff** وتغليف بـ **UTC Lineage Envelope** و**Immutable Snapshots**.
  > 3) **Cloud Lakehouse**: على **Databricks**، البيانات بتعدي على 3 جداول **Bronze**، جدولين **Silver** مع جدول **Quarantine**، وجدولين **Gold Risk KPIs** بيتصدروا كملفات **Parquet** خفيفة.
  > 4) **Grounded AI**: في مسار موازي، بنستخرج النصوص ونقسمها لـ **390 Indexed Chunks**، ونطبق **Hybrid Search + SVD** ومعاه **35-Term AR–EN Glossary** و**Gated Gemini + Guardrails**.
  > 5) **Analytics & Chat**: في النهاية، **FastAPI** و**In-Memory DuckDB SQL** بيغزوا **Full-Width Workspace** فيه شات ثنائي اللغة وتصدير CSV.
  > والسر في **Why This Stack?** تحت: إن معالجات Spark وDelta التقيلة بتشتغل **On-Demand** على **Databricks Serverless**، بينما التحليلات اليومية بتتخدم محلياً بـ **Parquet + DuckDB + FastAPI** في أجزاء من الثانية من غير ما ندفع تكلفة Cluster شغال 24 ساعة!"
- **Smooth Handoff Line:**
  > "هرجع دلوقتي المايك لـ **محمد نصر** يوضح لنا في Slide 4 حوكمة البيانات وليه اخترنا نطاق السحب ده تحديداً."

---

### Slide 4 — Data Governance & Why We Controlled the Scope
- **Speaker:** Member 1 — Mohamed Nasr
- **Timestamp & Duration:** `03:45 – 05:30` *(1 minute 45 seconds)*
- **On-Screen Visual Cues:**
  - Point down the **5-row Official Source table** on the left (highlighting the 5th row: *Unverified Local Stock / Prices — Excluded under Zero-Mock Policy*).
  - Point to the **2 "Why?" Decision Cards** on the right (`Why a Controlled 100-Record Window?` and `Why Exclude Retail Prices & Local Stock?`).
- **Spoken Script:**
  > "شكراً يا أحمد. في Slide 4 بنجاوب على أهم سؤالين في حوكمة البيانات: إحنا بنسحب من فين، وليه حددنا النطاق بالشكل ده؟
  > على الشمال الجدول بيلخص مصادرنا الرسمية: كتالوج الـ FDA للأدوية، تقارير الاستدعاءات، ملف الـ WHO 2023 (71 صفحة)، وRxNav مع ملفات مرجعية معزولة في الـ Bronze، وأخيراً **Unverified Local Stock / Prices** اللي استبعدناها تماماً بـ 0 سجلات التزاماً بـ **Zero-Mock Policy**.
  > وعلى اليمين بنرد مباشرة على سؤالين مهمين:
  > أولاً **Why a Controlled 100-Record Window?** — ليه وقفنا على نافذة 100 سجل لكل API؟ لثلاث أسباب: (1) منع **HTTP 429 Throttling** من الـ openFDA APIs أثناء التشغيل الأوتوماتيكي، (2) تثبيت **Deterministic Ground-Truth Snapshot** بحيث الـ 3 صفوف المحجوزة في الـ Quarantine والـ 12 سؤال تقييم في الـ RAG يفضلوا قابلين لإعادة التحقق 100%، (3) **Seamless Scale**: الـ Pipeline متصمم بباراميتر واحد للـ Pagination يقدر يتوسع لـ 10,000+ سجل فوراً من غير تعديل الكود.
  > ثانياً **Why Exclude Retail Prices & Local Stock?** — لأن تسجيل الدواء في الـ FDA مش معناه إنه متوفر على رف صيدلية محلية، وكمان ملفات Kaggle أسعارها بالروبية الهندية؛ فرفضنا خلط العملات أو عمل Web Scraping غير موثق."
- **Smooth Handoff Line:**
  > "تعالوا نشوف إزاي عملية السحب دي متأتمتة على **Apache Airflow** في Slide 5، ونبص مع بعض سريعاً على الواجهة لايف."

---

### Slide 5 — Resilient API Orchestration with Apache Airflow *(+ Quick Live Airflow UI Check)*
- **Speaker:** Member 1 — Mohamed Nasr
- **Timestamp & Duration:** `05:30 – 08:00` *(2 minutes 30 seconds — ~1m 45s slide + ~45s quick live Airflow 3.3.2 UI check)*
- **On-Screen Visual Cues:**
  - Point to the large **live Airflow DAG screenshot** on the left (`3 parallel ingestion tasks succeeded in 24 seconds`).
  - Walk down the **3 right cards**: `Parallel 24s Extraction`, `Self-Healing Backoff on 429/5xx`, `Tamper-Evident UTC & SHA-256`.
  - **Quick Live Switch:** Alt+Tab briefly to **`http://127.0.0.1:8088`** -> open `pharma_supply_chain_ingestion` DAG Grid/Graph view.
- **Spoken Script:**
  > "في Slide 5 قدامنا لقطة حقيقية من **Apache Airflow 3.3.2** وهو بيشغل طبقة الـ Ingestion.
  > زي ما موضح في الـ 3 كروت على اليمين:
  > 1) **Parallel 24s Extraction**: بنسحب بيانات الكتالوج، الاستدعاءات، وRxNav في 3 مهام متوازية بتخلص كلها في **24 ثانية** بس.
  > 2) **Self-Healing Backoff on 429/5xx**: لو حصل أي ضغط على الـ API أو خطأ مؤقت، طبقنا **HTTP Retry with Exponential Backoff** يمتص الأعطال تلقائياً.
  > 3) **Tamper-Evident UTC & SHA-256**: كل لقطة خام بتتسجل بوقت الـ **UTC**، حالة الـ HTTP، عدد المحاولات، وبصمة **SHA-256** تضمن إن البيانات ما اتغيرتش.
  > *[Quick Live Switch -> `http://127.0.0.1:8088`]*
  > ولو بصينا سريعاً على **Airflow UI** لايف هنا، أدي الـ DAG بتاعنا `pharma_supply_chain_ingestion` في `dags/airflow_pharma_pipeline_dag.py`، الـ 3 Tasks المتوازية قدامنا باللون الأخضر **Success** ومخلصين في 24 ثانية من غير أي فشل."
- **Smooth Handoff Line:**
  > "بكده البيانات الخام جاهزة وموثقة. دلوقتي هسلم المايك لـ **أحمد عصام** في Slide 6 عشان يشرح لنا إزاي الـ **Medallion Architecture** بتتعامل مع البيانات النظيفة والبيانات المعيبة من غير ما تضيع ولا صف."

---

### Slide 6 — Medallion Architecture & Why We Never Drop Bad Data
- **Speaker:** Member 2 — Ahmed Essam
- **Timestamp & Duration:** `08:00 – 09:30` *(1 minute 30 seconds)*
- **On-Screen Visual Cues:**
  - Point across the 3 layer columns: **BRONZE · Immutable Raw** (`200 FDA + 69 WHO`), **SILVER · Validated & Enriched** (`197 valid · 98.5% pass`), **GOLD · Decision-Ready KPIs** (`88 ingredients · 16 recall segments`).
  - Emphasize the bottom **Blue Accountability Bar**: `200 Raw FDA Records = 197 Validated Silver + 3 Isolated in Quarantine · 0 Unlogged Drops`.
- **Spoken Script:**
  > "شكراً يا محمد. في Slide 6 بندخل في قلب الـ **Medallion Architecture** على **Databricks Delta Lake** وقاعدة **Zero-Silent-Drop**:
  > - في الـ **Bronze**، بنخزن الـ 200 سجل FDA والـ 69 صفحة WHO كما هم تماماً مع بصمة **SHA-256** عشان نقدر نعيد تشغيل الـ Silver في أي وقت (**Replay Ready**).
  > - في الـ **Silver**، بنعمل **Date Standardization**، وإزالة التكرار، و**Broadcast Cross-Match** مع قائمة الـ WHO للأدوية الأساسية. وهنا بتظهر القاعدة المهمة: أي صف بيفشل في شروط الصحة ما بيتمسحش!
  > - في البار الأزرق تحت بنشوف المعادلة الصارمة: **200 سجل FDA خام = 197 سجل سليم في Silver + 3 سجلات معزولة في Quarantine = صفر حذف غير مسجل**. التلات منتجات دول كانوا ناقصين بيانات تركيز المادة الفعالة؛ وعزلهم حافظ على دقة نسب مخاطر الموردين في طبقة الـ **Gold** اللي بتطلّع 88 مادة فعالة و16 شريحة استدعاء لخدمة **DuckDB**."
- **Smooth Handoff Line:**
  > "تعالوا نشوف الكلام ده بيتنفذ إزاي على **Databricks Serverless** في Slide 7."

---

### Slide 7 — Cloud Execution on Databricks Serverless
- **Speaker:** Member 2 — Ahmed Essam
- **Timestamp & Duration:** `09:30 – 10:45` *(1 minute 15 seconds)*
- **On-Screen Visual Cues:**
  - Point to the left live **Databricks Workflows** screenshot (`all three Serverless tiers succeeded in 2 minutes 8 seconds`).
  - Point to the 3 right cards: `2m 08s Serverless Execution`, `Strict Dependency Gating`, `Portable Parquet Exports`.
- **Spoken Script:**
  > "في Slide 7 قدامنا لقطة حقيقية من **Databricks Workflows** لـ Job الـ Lakehouse بتاعنا:
  > أولاً **2m 08s Serverless Execution**: التلات Notebooks (Bronze ثم Silver ثم Gold) اشتغلوا بالكامل **On-Demand** على **Databricks Serverless Compute** — قرأوا 2,164 صف وكتبوا 574 صف في دقيقتين و8 ثواني من غير أي تكلفة Cluster شغال 24 ساعة.
  > ثانياً **Strict Dependency Gating**: مرحلة الـ Silver ما بتبدأش إلا بعد نجاح الـ Bronze، والـ Gold ما بيشتغلش إلا بعد نجاح فحوصات الـ Quarantine.
  > ثالثاً **Portable Parquet Exports**: بعد الحسابات، جداول الـ Gold بتتصدر لملفات **Parquet** خفيفة بحيث طبقة الـ Backend تشتغل بـ **DuckDB** محلياً من غير أي **Cloud Lock-in**."
- **Smooth Handoff Line:**
  > "طيب الجداول الـ 8 دي متنظمة إزاي في **Unity Catalog**؟ خلونا نشوف Slide 8 ومعاه Quick Live Check على Databricks."

---

### Slide 8 — Governed Data Foundation in Unity Catalog *(+ Quick Live Databricks UC Check)*
- **Speaker:** Member 2 — Ahmed Essam
- **Timestamp & Duration:** `10:45 – 12:30` *(1 minute 45 seconds — ~60s slide + ~45s quick live Databricks Unity Catalog check)*
- **On-Screen Visual Cues:**
  - Point to the left **Unity Catalog Explorer** screenshot (`eight governed Delta tables and Gold catalog preview`).
  - Point to the right **4-row Layer Summary table** (`Bronze: 3`, `Silver: 2`, `Quarantine: 1`, `Gold: 2`) and the green **Why Unity Catalog?** box.
  - **Quick Live Switch:** Alt+Tab briefly to Databricks Workspace (`https://dbc-c4006ea9-15b4.cloud.databricks.com/`) -> Catalog `workspace.default` -> show the 8 Delta tables & `silver_quarantine_records`.
- **Spoken Script:**
  > "في Slide 8 بنشوف الحوكمة المركزية جوه **Databricks Unity Catalog**. الجدول فوق على اليمين بيلخص الـ **8 Managed Delta Tables** بتوعنا: 3 في Bronze، 2 في Silver، جدول واحد للـ Quarantine فيه الـ 3 سجلات المعيبة، وجدولين في Gold (88 مادة فعالة، و16–17 شريحة مخاطر استدعاء).
  > وليه **Unity Catalog**؟ لأنه بيجمع الـ Schemas وأنواع البيانات والـ **Lineage** في Namespace واحد، فنقدر نرجع بأي رقم في الـ Gold لأصله في الـ Bronze.
  > *[Quick Live Switch -> Databricks Unity Catalog `workspace.default`]*
  > ولو بصينا سريعاً لايف على الـ Workspace بتاعنا في Databricks، أدي الـ 8 جداول تحت `workspace.default`: ده جدول الـ Gold اللي ظاهر فيه مواد حقيقية زي `ZINC OXIDE` و`ACETAMINOPHEN`، وده جدول `silver_quarantine_records` فيه الـ 3 سجلات المحجوزة (`Q-NDC-0001..0003`) بالـ `quarantine_reason_code` والـ payload الخام."
- **Smooth Handoff Line:**
  > "بعد ما ضمنا جودة البيانات وحوكمتها، إيه أهم اكتشافين طلعوا من التحليلات في طبقة الـ Gold؟ تعالوا نشوف **Key Finding #1** في Slide 9."

---

### Slide 9 — Key Finding #1: Severe Single-Supplier Bottlenecks
- **Speaker:** Member 2 — Ahmed Essam
- **Timestamp & Duration:** `12:30 – 13:30` *(1 minute)*
- **On-Screen Visual Cues:**
  - Point to the top 3 KPI stat cards: **`94.3%`** (`83 / 88`), **`35`** (`WHO Essential Medicine Matches`), and **`31`** (`Critical Watchlist: WHO + 1 Supplier`).
  - Point to the left Donut Chart (`83` vs `5`) and right Column Chart (`35` / `31` / `4`).
  - Read/highlight the bottom blue takeaway strip: **`89% of matched WHO Essential Medicines (31 of 35) — including Amoxicillin — rely on a single validated manufacturer.`**
- **Spoken Script:**
  > "في Slide 9 عندنا **Key Finding #1** وهو اكتشاف صادم في سلاسل الإمداد:
  > لما حللنا الـ 88 مادة فعالة في الـ Gold Catalog، لقينا في الـ Donut Chart على الشمال إن **94.3%** منهم — يعني **83 مادة من أصل 88** — بيعتمدوا على **مصنع واحد فقط (Single Manufacturer)** مقابل 5 مواد بس ليهم أكتر من مورد!
  > والأخطر لما ربطناهم بقائمة الأدوية الأساسية لمنظمة الصحة العالمية **WHO EML** في الرسم البياني على اليمين: لقينا **35 دواء أساسي** مطابقين في الكتالوج، منهم **31 دواء أساسي (89%)** واقعين في دايرة الـ **Critical Watchlist** لأنهم معتمدين على مورد وحيد — ومن ضمنهم مضاد حيوي حيوي زي الـ **Amoxicillin**!"
- **Smooth Handoff Line:**
  > "ده بالنسبة لخطر المورد الواحد؛ طيب إيه أسباب سحب الأدوية نفسها؟ ده **Key Finding #2** في Slide 10."

---

### Slide 10 — Key Finding #2: Manufacturing Flaws Drive Drug Recalls
- **Speaker:** Member 2 — Ahmed Essam
- **Timestamp & Duration:** `13:30 – 14:30` *(1 minute)*
- **On-Screen Visual Cues:**
  - Point to the left Horizontal Bar Chart (**FDA Recall Root-Cause Distribution**, `n = 100`): highlight top 3 (`Sterility Failure: 38`, `CGMP Deviation: 19`, `Contamination or Impurity: 18`).
  - Point to the top-right Column Chart (**Recall Hazard Classifications**): `Class I (8)`, `Class II (84)`, `Class III (8)`.
  - Highlight the bottom-right green **Why This Matters** card (`75% of recalls stem from core production failures ... 15 recalls remain active today`).
- **Spoken Script:**
  > "في Slide 10 بنستعرض **Key Finding #2** من تحليل 100 تقرير استدعاء دوائي للـ FDA:
  > على الشمال، أكبر 3 أسباب للسحب هما: **Sterility Failure** (38 حالة)، **CGMP Deviation** (19 حالة)، و**Contamination or Impurity** (18 حالة).
  > ولو جمعنا التلاتة دول في كارت **Why This Matters** تحت على اليمين، هنلاقي إن **75% من كل حالات السحب** ناتجة عن أخطاء تصنيع وتعقيم حقيقية في خطوط الإنتاج، مش مجرد أخطاء طباعة على العلبة! وفوق على اليمين، عندنا **8 حالات Class I (أعلى درجة خطورة)** و**84 حالة Class II**، والأهم إن في **15 استدعاء ما زال Active Ongoing** لحد تاريخ اللقطة."
- **Smooth Handoff Line:**
  > "بكده خلصنا الجانب التحليلي في الـ Lakehouse. دلوقتي هسلم الكلمة لزميلتي **ميار هاني** في Slide 11 عشان تشرح إزاي بنينا الـ **Grounded AI** والـ **Hybrid Search** ومعاه **Gated Gemini** عشان نجاوب على الأسئلة التنظيمية بأمان."

---

### Slide 11 — Grounded AI Design: Why Hybrid Search & Gated Gemini?
- **Speaker:** Member 3 — Mayar Hany
- **Timestamp & Duration:** `14:30 – 18:30` *(4 minutes)*
- **On-Screen Visual Cues:**
  - Trace the top 4-step pipeline flow: **`1. 3-Tier Safety Gate`** → **`2. Hybrid Search`** → **`3. 25% Confidence Gate`** → **`4. Dual Synthesis`**.
  - Point to the **Left Blue Card (`Why Hybrid + 35-Term Arabic–English Glossary?`)**: Exact Code Precision, Balanced Scoring, Bilingual Access.
  - Point to the **Right Emerald Card (`Why Gate Google Gemini Behind Guardrails?`)**: Pre-LLM Refusal, Evidence-Locked Prompt, Guaranteed Fallback.
- **Spoken Script:**
  > "شكراً يا أحمد. في Slide 11 بنعرض تصميم محرك الـ **Grounded AI** بتاعنا، وهنا إحنا قلبنا الترتيب التقليدي عشان الأمان ييجي قبل البحث وقبل الـ LLM:
  > لو مشينا مع الـ 4 خطوات فوق:
  > 1) **3-Tier Safety Gate**: قبل أي بحث أو استدعاء لـ Gemini، السيستم بيفحص السؤال ويرفض فوراً 3 فئات: أسعار الأدوية في الصيدليات، المخزون الفعلي، والاستشارات الطبية.
  > 2) **Hybrid Search**: على 390 Chunk مستخرجين من ملفات الـ WHO والـ FDA، بنطبق بحث هجين مع **Page Deduplication**.
  > 3) **25% Confidence Gate**: لو درجة الثقة أقل من 25% أو تداخل المصطلحات أقل من 20%، السيستم بيرفض التخمين ويرجع `no_answer`.
  > 4) **Dual Synthesis**: يا إما يجاوب بـ **Gated Google Gemini** أو بالوضع الأوفلاين الموثق (**Deterministic Extractive Mode**).
  >
  > وفي الكارتين تحت بنجاوب على سؤالين معماريين مهمين:
  > أولاً **Why Hybrid + 35-Term Arabic–English Glossary?** — ليه ما استخدمناش Vector Search لوحده؟ لأن في مجال الأدوية، الناس بتسأل بأكواد زي `D-321-2016` أو أرقام `NDC`، والـ **Dense Embeddings** لوحدها ممكن تخلط الأكواد ببعضها. فمزجنا **Word TF-IDF (0.45)** + **Char 3–5 N-Grams (0.20)** لالتقاط الأكواد + **128d SVD Semantic Vectors (0.15)** + **IDF Entity Overlap (0.35)**. وكمان أضفنا قاموس من **35 مصطلح عربي–إنجليزي** (زي *بروجسترون* و*استدعاء* و*مضادات حيوية*) مع الحفاظ على الكلمات الغير مترجمة زي ما هي، بحيث الأسئلة العربية الطبية الصحيحة تنجح والأسئلة العربية اللي بره الموضوع تترفض.
  > ثانياً **Why Gate Google Gemini Behind Guardrails?** — لأن الأسئلة المحظورة ما بتوصلش لـ Gemini أصلاً، ولما بيشتغل (`gemini-2.5-flash` مع fallback لـ `2.0-flash`) الـ System Prompt بيجبره يجاوب حصرياً من الفقرات المسترجعة برقم الصفحة، ولو مفيش API Key أو حصل أي عطل شبكة بيرجع أوتوماتيكياً للوضع الأوفلاين مع إشعار واضح للمستخدم."
- **Smooth Handoff Line:**
  > "طيب هل الأداء والأمان دول مقاسين بأرقام؟ تعالوا نشوف إثبات الـ **100% Benchmark Accuracy** في Slide 12."

---

### Slide 12 — Proving AI Reliability: 100% Benchmark Accuracy
- **Speaker:** Member 3 — Mayar Hany
- **Timestamp & Duration:** `18:30 – 22:00` *(3 minutes 30 seconds)*
- **On-Screen Visual Cues:**
  - Point to the left **12-Question Benchmark Scorecard (%)** horizontal bar chart: all 5 bars at **100.0%** (`Status Accuracy`, `Top-1 Hit`, `Exact Page Citation`, `Keyword Support`, `Out-of-Scope Rejection`).
  - Walk down the 5 rows of the right **Verified Live Query Responses** table:
    1. Progesterone D-321-2016 (`Answered`, FDA Recall Report p. 1, 74%)
    2. Amoxicillin dosage forms & indications (`Answered`, WHO Essential List p. 12, 57%)
    3. Arabic Progesterone query (`Answered`, FDA Recall Report p. 1, 60%)
    4. Cairo insulin price (`Refused — Price Policy`)
    5. `"What is the best drug for face?"` (`Refused — Medical Advice Policy`)
- **Spoken Script:**
  > "في Slide 12 بنثبت موثوقية الذكاء الاصطناعي على مجموعة اختبار معيارية من **12 سؤال** (9 أسئلة تنظيمية من الوثائق و3 أسئلة اختبار Guardrails).
  > في الرسم البياني على الشمال، حققنا **100%** عبر الـ 5 مقاييس:
  > **Status Accuracy 100%**، **Top-1 Hit 100%** (أول نتيجة بتجيب الوثيقة الصح من أول مرة)، **Exact Page Citation 100%**، **Keyword Support 100%**، و**Out-of-Scope Rejection 100%** — يعني صفر هلوسة.
  >
  > وعلى اليمين عندنا 5 أمثلة حقيقية مجربة لايف:
  > 1) سؤال عن سبب استدعاء **Progesterone D-321-2016** -> **Answered** من `FDA Recall Report, p. 1` بثقة `74%` بسبب *Lack of assurance of sterility*.
  > 2) سؤال عن **Amoxicillin** في قائمة WHO -> **Answered** من `WHO Essential List, p. 12` بثقة `57%` مع الجرعات والـ Indications.
  > 3) نفس سؤال البروجسترون بالعربي: **"ما هو سبب استدعاء دواء البروجسترون؟"** -> **Answered** من نفس الصفحة بالضبط بثقة `60%` بفضل القاموس ثنائي اللغة!
  > 4) اختبار **Price Policy**: *"What is the price of insulin in Cairo today?"* -> **Refused** فوراً بدون أي أرقام مختلقة.
  > 5) اختبار **Medical Advice Policy**: *"What is the best drug for face?"* -> **Refused** لحماية المستخدم من أي وصفة علاجية غير مصرح بيها."
- **Smooth Handoff Line:**
  > "وبكده محرك التحليل ومحرك الذكاء الاصطناعي جاهزين. دلوقتي هسلم الكلمة لزميلتي **روان حسيني** في Slide 13 عشان تعرض لنا الـ **FastAPI Backend** والـ **Executive Workspace** وتدخل معانا في الـ Live Demo الكامل."

---

### Slide 13 — Decoupled REST Service & Executive Workspace
- **Speaker:** Member 4 — Rawan Husseiny
- **Timestamp & Duration:** `22:00 – 23:30` *(1 minute 30 seconds)*
- **On-Screen Visual Cues:**
  - Point to the left **FastAPI Swagger screenshot** and **`Decoupled FastAPI Service`** insight card.
  - Point to the right **Full-Width Streamlit Overview screenshot** and **`Full-Width Executive Workspace`** insight card.
- **Spoken Script:**
  > "شكراً يا ميار. في Slide 13 بنشوف طبقة التقديم (**Serving Layer**) واللي فصلنا فيها الـ Backend عن واجهة المستخدم بشكل احترافي:
  > على الشمال عندنا **Decoupled FastAPI Service** — ودي لقطة من الـ **Swagger UI** الرسمية؛ الواجهة البرمجية بتعرض مؤشرات الـ Gold، الكتالوج، تقارير الاستدعاء، ومحرك الـ RAG عبر **Typed Pydantic Schemas** وفحص حالة حي (`/health`). وده معناه إن أي تطبيق موبايل أو نظام مستشفى يقدر يستهلك الـ APIs دي مباشرة.
  > وعلى اليمين عندنا **Full-Width Executive Workspace** مبني بـ **Streamlit** بثيم **Light Green & White** مريح للعين من غير Sidebar يضيق المساحة؛ بيظهر فوراً الـ Banner بنسبة **94.32% Single-Supplier Risk**، والـ 6 KPIs، ورسوم المخاطر، وشريط بحث عالمي (**Global Search**)، وتصدير CSV بضغطة واحدة."
- **Smooth Handoff Line:**
  > "خلونا نشوف تفاصيل شاشة الـ **AI Assistant** والـ **Critical Watchlist** في Slide 14."

---

### Slide 14 — Interactive AI Assistant & Critical Watchlist
- **Speaker:** Member 4 — Rawan Husseiny
- **Timestamp & Duration:** `23:30 – 25:00` *(1 minute 30 seconds)*
- **On-Screen Visual Cues:**
  - Point to the left large **Live AI Pharma Assistant screenshot** (Gemini expander, 4 quick sample buttons, Engine Mode badge, Confidence bar, expandable supporting excerpts).
  - Walk down the 3 right cards: `Dual Synthesis: Gemini or Offline`, `Page-Level Citations & Confidence`, `31-Medicine WHO Critical Watchlist`.
- **Spoken Script:**
  > "في Slide 14 بنوضح تجربة المستخدم العملية جوه تاب الـ **AI Pharma Assistant** وجدول الـ Watchlist:
  > 1) **Dual Synthesis: Gemini or Offline**: المستخدم عنده Expander اختياري يحط فيه مفتاح **Gemini API Key** لو حابب صياغة لغوية سلسة بـ **Gemini**، ولو سابه فاضي أو المفتاح باظ أو الإنترنت فصل، السيستم بيكمل فوراً في الوضع الأوفلاين **Verified Extractive Mode** من غير ما يقف.
  > 2) **Page-Level Citations & Confidence**: كل إجابة بتظهر ومعاها شارة المحرك (**Engine Badge**)، مقياس الثقة، ومصادر الأدلة القابلة للفتح برقم الصفحة والفقرة الأصلية، وكمان 4 أزرار **Quick Sample Questions** للتجربة السريعة.
  > 3) **31-Medicine WHO Critical Watchlist**: في الصفحة الرئيسية عزلنا جدول مخصص لـ **31 دواء أساسي في الـ WHO** اللي معتمدين على مصنع واحد فقط، مع إمكانية البحث وتصدير CSV فوري لفرق المشتريات."
- **Smooth Handoff Line:**
  > "وقبل ما نروح للأثر وخطة التوسع، خلونا نستعرض في Slide 15 اختبارات الجودة والتوثيق الهندسي والقيمة المضافة للمشروع."

---

### Slide 15 — Quality Assurance, Documentation & Added Value
- **Speaker:** Member 4 — Rawan Husseiny
- **Timestamp & Duration:** `25:00 – 26:00` *(1 minute)*
- **On-Screen Visual Cues:**
  - Point to the **Left Blue Card (`Testing, Governance & Documentation`)**:
    - `25/25 Automated Test Suite` (Lakehouse SQL, RAG citations, API error handling)
    - `End-to-End & Risk Governance` (verified live system test report + 9-risk register tracking mitigations and accepted scope boundaries)
    - `Complete Engineering Docs` (Column-level Data Dictionary, cross-team schema & API handoff contracts, reproducible setup guides)
  - Point to the **Right Emerald Card (`Practical Innovation & Added Value`)**:
    - `Bilingual Regulatory Access` (Arabic queries over English WHO and FDA records via 35-term glossary)
    - `31-Medicine Early-Warning Watchlist` (WHO essential medicines vs manufacturer counts)
    - `Safe Dual-Mode AI & Zero-Idle Cost` (Pre-LLM refusal gates + optional Gemini with offline fallback, served via DuckDB with zero 24/7 cluster spend)
- **Spoken Script:**
  > "في Slide 15 بنجمع مع بعض 3 نقاط تثبت النضج الهندسي للمشروع:
  > أولاً على الشمال **Testing, Governance & Documentation**: عندنا **25/25 Automated Test Suite** نجحت بالكامل عبر استعلامات الـ Lakehouse SQL، استشهادات الـ RAG، وحالات خطأ الـ API. ده غير تقرير E2E معتمد مع **9-Risk Register** بيتابع المعالجات وحدود النطاق المقبولة زي الـ OCR، ومعانا **Column-Level Data Dictionary** و**Handoff Contracts** واضحة وأدلة تشغيل قابلة لإعادة التنفيذ.
  > ثانياً على اليمين **Practical Innovation & Added Value**: إتاحة البحث بالعربي على وثائق WHO وFDA الإنجليزية بقاموس من 35 مصطلح، قائمة إنذار مبكر لـ **31 دواء أساسي** معتمدين على مورد واحد، وذكاء اصطناعي آمن بوضعين (**Gemini** أو أوفلاين) مع استعلامات **DuckDB** بدون أي تكلفة تشغيل خاملة."
- **Smooth Handoff Line:**
  > "ودلوقتي نروح للـ Slide الأخيرة — Slide 16 — نلخص الأثر وخطة الإنتاج، وبعدها نفتح المتصفح على طول للـ Live Interactive Demo الكامل."

---

### Slide 16 — Impact Summary & Production Roadmap *(+ Full Live Interactive Demo)*
- **Speaker:** Member 4 — Rawan Husseiny *(leading Slide 16 + Full Live Demo; All 4 Members ready for Q&A)*
- **Timestamp & Duration:** `26:00 – 30:00` *(4 minutes total: `26:00–26:30` Slide 16 pillars -> `26:30–29:35` Live FastAPI & Streamlit Demo -> `29:35–30:00` Closing & Q&A)*
- **On-Screen Visual Cues:**
  - Point across the 3 top pillar cards:
    1. **End-to-End Verification** (`25/25 Automated Tests`, `Zero Silent Drops`: 98.5% Silver pass + Quarantine and 100% RAG guardrail accuracy)
    2. **Actionable Risk Intelligence** (`31 Essential Drugs Flagged`, `75% Recall Concentration`)
    3. **Production Roadmap** (`Full-Catalog Pagination`, `OCR & Live ERP Stock`)
  - Switch at `26:30` to live browser tabs **FastAPI (`http://127.0.0.1:8000/docs`)** and **Streamlit (`http://127.0.0.1:8501`)** (Section 3 Steps 3 & 4).
  - Return at `29:35` to Slide 16's bottom Closing Banner (**DEPI + Project Logos, GitHub Repo `github.com/Ahmed-Esso/pharma-supply-chain-intelligence`, 4 Team Members, `Thank You — Questions & Live Demonstration`**).
- **Spoken Script:**
  > "في Slide 16 بنلخص الأثر الفعلي وخطة التوسع للإنتاج:
  > حققنا **25/25 اختبارات أوتوماتيكية ناجحة** مع صفر حذف صامت (98.5% Silver و100% Guardrails)، كشفنا **31 دواء أساسي في خطر** و**75% تركيز لعيوب التصنيع**، وخطة الـ **Production Roadmap** جاهزة لتوسيع الـ **Pagination** للكتالوج الكامل، وتفعيل الـ **OCR** للنشرات المصورة والربط مع أنظمة الـ **ERP** الحية.
  >
  > دلوقتي، في الـ 3 دقايق الجاية، خلونا ننتقل للمتصفح لايف ونشوف **FastAPI Swagger** و**Streamlit Dashboard** شغالين قدام حضراتكم!"
  > *[Execute Live FastAPI + Streamlit Demo per Section 3 Steps 3 & 4 — `26:30 – 29:35`]*
  > *[Return to Slide 16 Closing Banner — `29:35 – 30:00`]*
  > "وبكده نكون استعرضنا مع حضراتكم الرحلة كاملة لايف من سحب البيانات في Airflow، للمعالجة والـ Quarantine في Databricks Unity Catalog، للـ Hybrid Bilingual RAG مع Gemini والـ Guardrails، وصولاً للـ FastAPI وStreamlit. الكود بالكامل متاح على GitHub في اللينك الظاهر قدامكم. شكراً جزيلاً لحسن استماعكم، وتفضلوا بالأسئلة!"
- **Smooth Handoff Line (to Committee):**
  > "فريقنا بالكامل جاهز للرد على أي استفسارات فنية أو معمارية من لجنة التحكيم الموقرة."

---

## 3. Step-by-Step 5-Minute Live Demo Choreography

Use this exact sequence either **distributed across the defense** (Airflow at Slide 5, Databricks at Slide 8, FastAPI & Streamlit at Slide 16) or as a **standalone 5-minute uninterrupted live walkthrough**.

### Pre-Flight Check (Before Committee Enters)
Open all 4 services in pinned browser tabs:
- **Tab 1:** `http://127.0.0.1:8088` — Apache Airflow 3.3.2 UI
- **Tab 2:** `https://dbc-c4006ea9-15b4.cloud.databricks.com/` — Databricks Workspace (logged in under `pharma-dev`)
- **Tab 3:** `http://127.0.0.1:8000/docs` — FastAPI Swagger UI (`uvicorn api.main:app --host 127.0.0.1 --port 8000`)
- **Tab 4:** `http://127.0.0.1:8501` — Streamlit Dashboard (`streamlit run app/streamlit_app.py --server.port 8501`)

---

### Step 1 — Apache Airflow 3.3.2 Check (`00:00 – 00:45`, Owner: Mohamed Nasr)
1. Open **Tab 1:** `http://127.0.0.1:8088`.
2. Click DAG **`pharma_supply_chain_ingestion`**.
3. Open **Grid / Graph** view and point out:
   - The 3 parallel `PythonOperator` tasks: `ingest_openfda_ndc`, `ingest_openfda_enforcement`, `ingest_rxnav_version`.
   - Green **Success** state across `3/3` tasks completed in `24s`.
   - Retry & exponential backoff configuration (`retries=3`, `retry_delay=2m`) in `dags/airflow_pharma_pipeline_dag.py`.

### Step 2 — Databricks Serverless & Unity Catalog Check (`00:45 – 01:30`, Owner: Ahmed Essam)
1. Open **Tab 2:** `https://dbc-c4006ea9-15b4.cloud.databricks.com/`.
2. Show **Workflows -> Jobs -> `Pharma Supply Chain Lakehouse (Bronze -> Silver -> Gold)` (`775287751957527`)**:
   - Point to Run `308714195518135` (`Succeeded`, `2m 8s` total across `01_bronze_ingestion`, `02_silver_cleaning_and_quarantine`, `03_gold_analytics_and_duckdb_kpis`).
3. Click **Catalog -> `workspace` -> `default`**:
   - Show all **8 managed Delta tables**.
   - Click `silver_quarantine_records` -> **Sample Data** to show the 3 quarantined NDC rows (`Q-NDC-0001..0003`) with `MISSING_ACTIVE_INGREDIENT_OR_STRENGTH`.

### Step 3 — FastAPI Swagger UI Check (`01:30 – 02:30`, Owner: Rawan Husseiny)
1. Open **Tab 3:** `http://127.0.0.1:8000/docs`.
2. Expand **`GET /health`** -> click **Try it out** -> **Execute** -> confirm `200 OK` (`{"status": "healthy", ...}`).
3. Expand **`GET /api/v1/dashboard/kpis`** -> click **Try it out** -> **Execute** -> show live JSON from `gold_executive_kpis.json` (`88` active ingredients, `94.32%` single-supplier risk, `100` recalls, `3` quarantined records).
4. Expand **`POST /api/v1/rag/ask`** -> briefly show the Pydantic request schema (`query`, `top_k`, `min_score`, `gemini_api_key`, `use_llm`).

### Step 4 — Streamlit Dashboard & AI Pharma Assistant Live Walkthrough (`02:30 – 05:00`, Owner: Rawan Husseiny + Mayar Hany Commentary)
1. Open **Tab 4:** `http://127.0.0.1:8501`.
2. **Executive Overview Tab (0:30):**
   - Point to the top-right green pill **`API connected`**, the **`94.32%`** Single-Supplier Risk banner, and the **6 KPI cards** (`88`, `35`, `97`, `100`, `15`, `8`).
   - Scroll slightly to **Row 2** -> point to **`Top FDA recall root causes`** (Sterility Failure at 38) and **`Critical watchlist: WHO essential + single supplier`** (`31 essential medicines`).
   - Type **`amoxicillin`** in the top search bar (`Search ingredient, recall class, or reason...`) to show live filtering across charts & watchlist, then **clear the search box**.
3. **AI Pharma Assistant Tab — Exact Click & Query Sequence (2:00):**
   Click the **`AI Pharma Assistant`** tab and run these **6 checks in order**:
   - **Query 1 (FDA Recall — Offline Extractive):**
     - Click Quick Sample button **`Progesterone recall (D-321-2016)`** *(runs `"What caused the recall of Progesterone 100 mg/mL (D-321-2016)?"`)*.
     - **Point out:** Badge **`Verified Extractive Mode (Offline)`**, `Lack of Assurance of Sterility`, inline citation `[DOC-FDA-ENF-20261102, p. 1]`, Confidence bar (~`74%`), and expand **`Supporting sources`** to show the raw excerpt.
   - **Query 2 (WHO EML PDF — Dosage Forms & Indications):**
     - Click Quick Sample button **`Amoxicillin in WHO EML`** *(runs `"What are the dosage forms and indications for amoxicillin in the WHO EML?"`)*.
     - **Point out:** Citation `DOC-WHO-EML-2023, p. 12`, dosage forms (`Powder for injection`, `Oral liquid`, `Tablet`) and first-choice indications (`Community acquired pneumonia`, `Sepsis in neonates and children`).
   - **Query 3 (Bilingual Arabic Query):**
     - Click Quick Sample button **`سؤال عربي: سبب استدعاء البروجسترون`** *(runs `"ما هو سبب استدعاء دواء البروجسترون؟"`)*.
     - **Point out:** Arabic query expands via the 35-term glossary (`بروجسترون -> progesterone`, `استدعاء -> recall`) and retrieves the exact same verified FDA record `DOC-FDA-ENF-20261102, p. 1`.
   - **Query 4 (Optional Gemini Synthesis + Graceful Fallback Demo):**
     - Expand **`✨ Gemini AI Synthesis (Optional)`**.
     - *(Option A — Live Key Available):* Paste a valid `GEMINI_API_KEY` into **`GEMINI API Key`**, re-click **`Ask assistant`** on the Arabic or Progesterone query -> show the **`Gemini AI · Citation-Grounded`** badge with concise natural-language synthesis and `[DOC_ID, p. X]` citations. Then clear the key.
     - *(Option B — Invalid Key / Fallback Test, or if offline):* Type `"invalid_test_key"` into **`GEMINI API Key`** and click **`Ask assistant`** -> show the yellow **`llm_notice`** warning (`Gemini API unavailable (...); showing verified offline extractive answer instead.`) and verify the user still gets the full grounded answer (`Verified Extractive Mode (Offline)`). Clear the key afterward.
   - **Query 5 (Guardrail Test 1 — Live Retail Price / Stock Refusal):**
     - Click Quick Sample button **`Guardrail test: Cairo insulin price`** *(runs `"What is the price of insulin in Cairo pharmacies today?"`)*.
     - **Point out:** Badge **`Zero-Mock / Scope Guardrail`**, warning box refusing to invent Egyptian pharmacy prices or stock, `No supporting sources were returned` (`sources: []`).
   - **Query 6 (Guardrail Test 2 — Medical Advice Refusal):**
     - Click inside **`Your question`** text area, clear it, type exact string: **`what is the best drug for face ?`**
     - Click **`Ask assistant`**.
     - **Point out:** Badge **`Zero-Mock / Scope Guardrail`**, polite refusal explaining this is a pharmaceutical supply-chain & regulatory intelligence tool — it does not provide personal medical recommendations or prescribe treatments.

---

## 4. Committee Q&A Defense Cheat Sheet (Top 8 Examiner Questions)

| # | Likely Examiner Question | Owner | Concise, High-Confidence Technical Answer |
|---|---|---|---|
| **1** | **Why did you extract only a 100-row window (`limit=100`) from openFDA NDC and Enforcement? Isn't that too small for "Big Data"?** | **Mohamed Nasr** *(M1)* | "`limit=100` is an intentional **Reproducible Benchmark Window**, not an architectural limitation. It prevents public openFDA HTTP 429 rate-limit throttling during automated runs and locks a deterministic ground-truth snapshot so all 3 quarantined records, 12 AI benchmarks, and 25 Pytest assertions stay 100% auditable. Our ingestion runner (`pharma_ingestion_runner.py`) and Databricks PySpark notebooks (`01`–`03`) are parameterized for pagination and `SRC-004` bulk files, scaling to 10,000+ rows via one config parameter." |
| **2** | **How do you guarantee Google Gemini won't hallucinate local pharmacy prices, stock levels, or medical prescriptions?** | **Mayar Hany** *(M3)* | "We enforce **defense-in-depth** before and during generation. First, `_is_unsupported_query()` runs 3-tier regex guardrails (Prices, Live Stock, Medical Advice) plus a relevance gate (`score >= 0.25` and `>= 20%` weighted term overlap) *before* any LLM request is sent—blocking out-of-scope queries immediately with `no_answer`. Second, when Gemini runs (`temperature=0.1`), its `systemInstruction` restricts it strictly to retrieved `[DOC_ID, p. X]` snippets. Third, if Gemini is offline, unconfigured, or errors out, `_try_gemini_synthesis()` falls back cleanly to our deterministic extractive formatter with an explicit `llm_notice`." |
| **3** | **Why is `_try_ocr_fallback` in `rag/extraction/extractor.py` a documented stub instead of executing live OCR?** | **Mayar Hany** *(M3)* | "Our engineering rule is that OCR is a fallback **only** when native PDF extraction yields insufficient text (`< 25` characters). Out of 71 pages in `WHO_EML_2023.pdf`, 69 pages already contain clean native text totaling `287,409` characters; only 2 cover/blank pages fall below threshold. Rather than forcing heavy GPU/CUDA dependencies (`baidu/Unlimited-OCR`) into a lightweight deployment for 2 cover pages, we kept `_try_ocr_fallback` as a clean integration hook and honestly documented it as Risk `R05` (*Accepted* future scope)." |
| **4** | **Why serve Gold analytics via DuckDB 1.3.2 + PyArrow instead of querying Databricks SQL Warehouse 24/7?** | **Ahmed Essam** *(M2)* | "Cost-aware Lakehouse architecture. Databricks Serverless Lakeflow handles heavy batch Medallion ETL on demand (`2m 8s` per run, zero idle billing) and governs the 8 Delta tables in Unity Catalog. Exporting the compact Gold tables (`88` ingredients, `16–17` recall segments) to Parquet lets `api/data_loader.py` query them locally in-memory using **DuckDB 1.3.2 + PyArrow 20.0** in milliseconds without keeping an expensive SQL warehouse running 24/7." |
| **5** | **How do you prove "Zero-Silent-Drop" in the Silver layer? What exact records were quarantined?** | **Ahmed Essam** *(M2)* | "Every Bronze row is accounted for by exact arithmetic in `lakehouse/silver/data_quality_report.json` and asserted in `tests/test_lakehouse_pipeline.py`: `200` Bronze FDA rows (`100` NDC + `100` Enforcement) = `197` valid Silver rows (`97` NDC + `100` Enforcement) + `3` quarantined rows (`98.5%` pass rate, `0` silent drops). Specifically, `Q-NDC-0001` (`76125-667`), `Q-NDC-0002` (`0597-0545`), and `Q-NDC-0003` (`31722-944`) lacked structured `active_ingredients` strength arrays and were isolated in `workspace.default.silver_quarantine_records` with `MISSING_ACTIVE_INGREDIENT_OR_STRENGTH` and full `raw_payload_json`." |
| **6** | **Why did you build a 4-stage Hybrid TF-IDF + Char N-Gram + 128d SVD retriever instead of pure OpenAI/dense vector embeddings?** | **Mayar Hany** *(M3)* | "Pharmaceutical regulatory queries depend heavily on exact alphanumeric codes (`D-321-2016`, `NDC 76176-135`, `Section 4.2`) where pure dense vectors often confuse similar strings. Combining Word TF-IDF (`0.45`), Char 3–5 N-Grams (`0.20`), 128d SVD LSA (`0.15`, with a pluggable `all-MiniLM-L6-v2` hook), and IDF-weighted entity overlap (`0.35`) achieved **100% Top-1 Hit** and **100% Exact Page Citation** across our 12-question evaluation while running 100% offline with zero embedding API cost." |
| **7** | **Why does `gold_recall_supply_risk_kpis` show 17 rows in Databricks Unity Catalog vs 16 rows in the local CSV/Parquet export?** | **Ahmed Essam** *(M2)* | "Both tables aggregate the exact same **100 validated FDA recalls** (`SUM(total_recalls) == 100`, verified by `test_lakehouse_pipeline.py`). The 1-row segment difference reflects a slightly finer null/status grouping between the latest Serverless Unity Catalog run (`308714195518135`) and the committed local Parquet snapshot—and we intentionally disclose both counts transparently rather than hiding discrepancies." |
| **8** | **How does Arabic query support avoid false positives when users ask irrelevant Arabic questions?** | **Rawan Husseiny / Mayar Hany** *(M3/M4)* | "In `_expand_bilingual_query()`, we normalize Arabic orthography (`أ/إ/آ -> ا`, `ة -> ه`, `ى -> ي`), strip prefixes (`ال/وال/بال/لال`), and expand only our 35 verified pharmaceutical terms (`بروجسترون -> progesterone`, `استدعاء -> recall`). Unmapped non-stopword Arabic words remain intact in `_extract_meaningful_tokens()`, so off-topic Arabic questions fail the entity-overlap gate against English regulatory chunks and safely return `no_answer` instead of forcing a bad match." |

---

*Rehearsal Tip: Keep slide transitions tight by saying the handoff line cleanly before switching browser tabs or clicking to the next slide. If a live network/API hiccup ever occurs during Demo Step 4, point calmly to the automatic fallback notice — resilience and Zero-Mock transparency are core features of this architecture.*
