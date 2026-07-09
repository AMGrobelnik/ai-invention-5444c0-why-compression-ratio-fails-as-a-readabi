# gen_art_dataset_1 — test_idea

> Phase: `invention_loop` · round 1 · `gen_art`
> Run: `run_QCM8yilmghRH` — Why Compression Ratio Fails as a Readability Metric: A Systematic Evaluation on Benchmark Datasets
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_art_dataset_1` (sdk_openhands_agent)

### [1] SYSTEM-USER prompt · 2026-07-09 01:12:17 UTC

```
<workspace>
Your workspace: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/`:
GOOD: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/file.py`, `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>
<user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>
<artifact_plan>
id: gen_plan_dataset_1_idx1
type: dataset
title: Collect Readability Benchmark Datasets
summary: >-
  Collect and standardize CommonLit Readability Prize, WeeBit, Newsela, and OneStopEnglish datasets with human readability
  judgments for compression-based readability scoring validation. Output standardized JSON with text, readability_score, and
  metadata fields.
runpod_compute_profile: cpu_light
ideal_dataset_criteria: >-
  Datasets must contain: (1) text excerpts suitable for readability assessment (50-2000 words), (2) human readability judgments
  or grade-level labels as numeric scores, (3) sufficient samples (>500) for correlation analysis. Prefer datasets with explicit
  human ratings over proxy measures. All texts should be in English for initial validation. Format should be tabular (CSV,
  JSON, parquet, or HF dataset) for easy standardization. Target datasets: CommonLit (~2800 samples with human ratings), WeeBit
  (~1000+ samples with grade levels), Newsela (multi-level aligned texts), OneStopEnglish (triplets at 3 reading levels).
dataset_search_plan: |-
  EXECUTION PLAN FOR DATASET COLLECTOR:

  PHASE 1: SEARCH AND IDENTIFY DATASETS (1 hour)

  1. COMMONLIT READABILITY PRIZE DATASET (HIGHEST PRIORITY)
     Steps:
     a) Search HuggingFace Hub using aii-hf-datasets skill:
        - Query: 'commonlit readability'
        - Expected result: Dataset with ID like 'commonlitreadabilityprize' or similar
        - Check: 'loadable' status (prefer True), features contain 'text' and 'target'
     b) If not on HF, search web for Kaggle dataset:
        - Search: 'CommonLit Readability Prize Kaggle'
        - Download via Kaggle API: 'kaggle competitions download -c commonlit-readability-prize'
     c) Expected structure:
        - text/excerpt: string (text content)
        - target: float (human readability rating, ~-4 to 4 scale)
        - standard_error: float (optional)
        - id: string (optional)
     d) Document exact dataset ID or download command

  2. WEEBIT DATASET
     Steps:
     a) Search HuggingFace Hub:
        - Query: 'weebit readability'
        - Check for datasets with readability levels
     b) If not on HF, search web:
        - Search: 'WeeBit dataset download GitHub'
        - Look for papers referencing WeeBit with data links
     c) Expected structure:
        - text: string (document text)
        - readability_level: string or int (grade 5-12)
        - Possibly: topic, source
     d) Alternative names: 'WeeBit', 'WeeBit_readability', 'weebit-corpus'

  3. NEWSELA CORPUS (OPTIONAL - ACCESS MAY BE RESTRICTED)
     Steps:
     a) Search HuggingFace Hub:
        - Query: 'newsela'
        - Check for mirrored versions
     b) Search web:
        - Search: 'Newsela corpus research access'
        - Check: https://newsela.com/research/
     c) Expected structure:
        - Multiple versions of same article at different grade levels (3-12)
        - text: string (article text)
        - level: int (grade level)
        - topic: string
     d) Note: May require institutional access or data request

  4. ONESTOPENGLISH CORPUS
     Steps:
     a) Search HuggingFace Hub:
        - Query: 'onestopenglish'
        - Query: 'one stop english corpus'
     b) Search web:
        - Search: 'OneStopEnglish corpus GitHub'
        - Look for NLP research group repositories
     c) Expected structure:
        - 3 versions of 300 articles (elementary, intermediate, advanced)
        - text: string (article text)
        - level: string ('elementary', 'intermediate', 'advanced')
        - topic: string
     d) Value: Aligned texts at different levels ideal for compression ratio comparison

  PHASE 2: DOWNLOAD AND STANDARDIZE (3 hours)

  For each identified dataset:

  1. Download:
     - HF datasets: Use aii-hf-datasets download script
     - Kaggle: Use Kaggle API
     - Web download: Use requests with documented URL
     - Local files: Load from downloaded CSV/JSON

  2. Load and inspect:
     - Print column names and first 3 rows
     - Check data types and missing values
     - Verify readability scores are numeric

  3. Standardize to JSON schema:
     Output format for each row:
     {
       'text': string,  # The text content
       'readability_score': float,  # Human judgment or converted grade level
       'metadata': {
         'source': string,  # Dataset name
         'original_id': string,  # Original dataset ID if available
         'grade_level': string,  # Original grade level field if available
         'additional_info': dict  # Any additional relevant fields
       }
     }

  4. Conversion rules:
     - If readability_score is grade level (1-12): Keep as float
     - If readability_score is categorical (elementary/intermediate/advanced): Convert to 0/1/2 or map to grade equivalents (4/8/12)
     - If target is standardized score (CommonLit): Keep as float
     - Handle missing values: Drop rows with missing text or readability_score

  5. Validate:
     - Use aii-json skill to validate schema
     - Check all texts are non-empty strings
     - Check all readability_scores are numeric
     - Check for outliers (extreme scores or very short/long texts)

  PHASE 3: CREATE SPLITS (30 minutes)

  For each standardized dataset:
  1. FULL split: All valid samples
     - Save as: {dataset_name}_full.json
     - Use for final evaluation

  2. MINI split: 100 random samples
     - Use stratified sampling if readability_score has distinct groups
     - Save as: {dataset_name}_mini.json
     - Use for development and quick tests

  3. PREVIEW split: 5 samples
     - Select diverse examples (different scores, lengths)
     - Save as: {dataset_name}_preview.json
     - Use for quick inspection of data quality

  PHASE 4: VALIDATION AND OUTPUT (1.5 hours)

  1. Validate all output files:
     - Check JSON validity
     - Verify schema compliance
     - Check file sizes (should be <300MB)

  2. Compute statistics for each dataset:
     - Number of samples
     - Text length statistics (mean, min, max, std)
     - Readability score distribution (mean, min, max, std)
     - Missing values count

  3. Create manifest.json:
     {
       'datasets': [
         {
           'name': 'commonlit_readability',
           'source': 'HuggingFace: commonlitreadabilityprize',
           'samples': 2800,
           'fields': ['text', 'readability_score', 'metadata'],
           'statistics': {...},
           'files': {'full': ..., 'mini': ..., 'preview': ...}
         },
         ...
       ],
       'schema': {...},
       'collection_date': '...',
       'notes': '...'
     }

  4. Output location:
     - Save all files to: /ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/data/
     - Or standard artifact output location

  FALLBACK OPTIONS (if primary datasets unavailable):

  1. If CommonLit not available:
     - Search HF for: 'readability' datasets with human ratings
     - Check: 'wiki_readability', 'caml_readability', 'one-stop-english'
     - Use any dataset with numeric readability scores

  2. If WeeBit not available:
     - Search for: 'school_text', 'graded_text', 'reading_comprehension'
     - Check academic repositories (ETH, Stanford, etc.)

  3. If Newsela not accessible:
     - SKIP (optional dataset)
     - Use OneStopEnglish for multi-level text analysis

  4. If OneStopEnglish not available:
     - Search for: 'aligned_readability', 'multi_level_text'
     - Create synthetic aligned pairs from CommonLit (same topic, different scores)

  TROUBLESHOOTING:

  - HF dataset not loadable: Check 'has_loader_script' and dependencies
  - Kaggle API fails: Verify API credentials are set
  - Web download blocked: Try alternative mirrors or GitHub forks
  - Schema validation fails: Check field names and data types, provide clear error messages
  - File too large: Use streaming download or process in chunks

  SUCCESS CRITERIA:
  - At least 2 datasets successfully collected and standardized
  - At least 1 dataset with explicit human readability ratings (CommonLit preferred)
  - All output files pass JSON schema validation
  - manifest.json created with dataset statistics
  - Total collection time within 6 hour budget
target_num_datasets: 4
</artifact_plan>



<available_resources>
<software_constraints>
- Python only implementation
- Python standard library and all popular PyPI packages available (numpy, pandas, scikit-learn, scipy, matplotlib, requests, etc.)
- Local parallelism encouraged: multiprocessing, asyncio, threading — see aii-parallel-computing skill
- LLM API calls must go through OpenRouter only (no direct OpenAI, Anthropic, etc.)
- **HARD LIMIT**: Maximum $10 USD total spend on LLM API calls (OpenRouter). Track cumulative cost after every call and STOP IMMEDIATELY if approaching this limit. Never exceed this budget under any circumstances.
</software_constraints>

<skills>
Skills are self-contained capabilities with instructions, context, and tools.

- aii-web-tools: Web search (Serper), page/PDF fetch as markdown, regex grep over page/PDF text
- aii-semscholar-bib: Batch-fetch BibTeX from Semantic Scholar
- aii-openrouter-llms: Search and call 300+ LLMs via OpenRouter
- aii-hf-datasets: Search, preview, download HuggingFace datasets
- aii-owid-datasets: Search and load Our World in Data tables
- aii-lean: Compile/verify Lean 4 code, Mathlib search, tactic suggestions
- aii-image-gen: Generate/edit images via Gemini 3 Pro Image (Nano Banana Pro)
- aii-json: Validate JSON against schemas, generate mini/preview variants
- aii-paper-writing: Academic paper structure, bibliography, citations
- aii-paper-to-latex: Assemble LaTeX papers and compile to PDF
- aii-parallel-computing: GPU acceleration, CPU parallelism, async I/O
- aii-python: Python coding standards for experiment scripts
- aii-use-hardware: Detect CPU/RAM/GPU, memory-safe processing
- aii-long-running-tasks: Gradual scaling pattern for long-running tasks
- aii-colab: Google Colab runtime constraints for notebooks
- aii-file-size-limit: Check and split oversized output files
</skills>
</available_resources>

<available_data_sources>
Use the sources appropriate to your task. Read the relevant skill file BEFORE using each source.

- **HuggingFace Hub** (HF) — ML datasets (NLP, vision, tabular, benchmarks)
- **Our World in Data** (OWID) — Global statistics (energy, health, economics, environment, demographics)
- **Alternate methods** — Python/shell (sklearn.datasets, openml, direct URL, APIs, etc.)

If the plan specifies a source or one fits better, use it.
You may combine sources. Use web search (aii-web-tools skill) to research candidates (background, papers, provenance) — NOT to find/download datasets.
</available_data_sources>

<available_domain_handbooks>
Domain handbooks below capture expert knowledge for a specific field — its landscape, prior work, dead ends, evaluation norms, and what counts as a genuinely novel contribution. If one is relevant to your research topic, READ that skill BEFORE proceeding; read the most relevant one(s), or none if none apply. Use it for dataset selection, evaluation metrics, agent orchestration patterns.

- **aii-handbook-auto-multi-agent-llm-systems** — Verified field handbook for multi-agent LLM systems (MAS) research.
</available_domain_handbooks>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<repo_upload_exclusions>
Your finished workspace is published to a public GitHub repo. If it will hold files that should NOT be published — content-addressed caches (e.g. a `cache/` directory of thousands of hash-named files), large transient intermediates, model checkpoints, or scratch downloads — list regex patterns for them in the `upload_ignore_regexes` output field. Each pattern is matched against a path RELATIVE to your workspace root in POSIX form (e.g. `(^|/)cache/`, `(^|/)checkpoints/`). They apply on top of the built-in exclusions; leave the field empty if every workspace file should be published. Do NOT use this to hide real deliverables (code, results, datasets the paper relies on) — only genuine cache/scratch bulk.
</repo_upload_exclusions>

IMPORTANT: Your final response should be at most 300 characters long.

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Read and STRICTLY follow these skills: aii-python, aii-long-running-tasks, aii-json, aii-file-size-limit, aii-use-hardware, aii-parallel-computing.
TODO 2. Read skill files for your data sources (see <available_data_sources>) and domain handbook if applicable (see <available_domain_handbooks>). Based on plan and context, decide which source(s) to use. Include everything specified in the artifact plan, but you may also collect additional relevant data beyond what's listed. Run 32 diverse searches across chosen source(s) — BROAD, GENERAL terms, not very specific. Parallelize where supported.
TODO 3. Identify the 16 most promising datasets. IMPORTANT: Only consider datasets under 300MB. Preview/inspect sample rows for each candidate. Parallelize previews.
TODO 4. Research each candidate BEFORE choosing which to download. For each, search the web (aii-web-tools skill): dataset name, papers citing it, original source/task, popularity. Red flags: no search results, no papers, anonymized features (F1, F2...), <100 downloads, no documentation. Green flags: papers using it, clear documentation, meaningful features, established benchmark. Also consider: will features/structure allow meaningful evaluation of the planned method?
TODO 5. Decide which to KEEP vs DISCARD. Look for: clear structure, relevant fields, quality examples matching requirements, confirmed provenance. Determine which 8 datasets have the most suitable data. Download and save to `temp/datasets/`. Parallelize downloads.
</todos>
```

### [2] HUMAN-USER prompt · 2026-07-09 01:12:17 UTC

```
Propose a simple, novel ML method for scoring text readability and validate it.
```

### [3] SYSTEM-USER prompt · 2026-07-09 01:12:31 UTC

````
<workspace>
Your workspace: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/`:
GOOD: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/file.py`, `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>
<user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>
<artifact_plan>
id: gen_plan_dataset_1_idx1
type: dataset
title: Collect Readability Benchmark Datasets
summary: >-
  Collect and standardize CommonLit Readability Prize, WeeBit, Newsela, and OneStopEnglish datasets with human readability
  judgments for compression-based readability scoring validation. Output standardized JSON with text, readability_score, and
  metadata fields.
runpod_compute_profile: cpu_light
ideal_dataset_criteria: >-
  Datasets must contain: (1) text excerpts suitable for readability assessment (50-2000 words), (2) human readability judgments
  or grade-level labels as numeric scores, (3) sufficient samples (>500) for correlation analysis. Prefer datasets with explicit
  human ratings over proxy measures. All texts should be in English for initial validation. Format should be tabular (CSV,
  JSON, parquet, or HF dataset) for easy standardization. Target datasets: CommonLit (~2800 samples with human ratings), WeeBit
  (~1000+ samples with grade levels), Newsela (multi-level aligned texts), OneStopEnglish (triplets at 3 reading levels).
dataset_search_plan: |-
  EXECUTION PLAN FOR DATASET COLLECTOR:

  PHASE 1: SEARCH AND IDENTIFY DATASETS (1 hour)

  1. COMMONLIT READABILITY PRIZE DATASET (HIGHEST PRIORITY)
     Steps:
     a) Search HuggingFace Hub using aii-hf-datasets skill:
        - Query: 'commonlit readability'
        - Expected result: Dataset with ID like 'commonlitreadabilityprize' or similar
        - Check: 'loadable' status (prefer True), features contain 'text' and 'target'
     b) If not on HF, search web for Kaggle dataset:
        - Search: 'CommonLit Readability Prize Kaggle'
        - Download via Kaggle API: 'kaggle competitions download -c commonlit-readability-prize'
     c) Expected structure:
        - text/excerpt: string (text content)
        - target: float (human readability rating, ~-4 to 4 scale)
        - standard_error: float (optional)
        - id: string (optional)
     d) Document exact dataset ID or download command

  2. WEEBIT DATASET
     Steps:
     a) Search HuggingFace Hub:
        - Query: 'weebit readability'
        - Check for datasets with readability levels
     b) If not on HF, search web:
        - Search: 'WeeBit dataset download GitHub'
        - Look for papers referencing WeeBit with data links
     c) Expected structure:
        - text: string (document text)
        - readability_level: string or int (grade 5-12)
        - Possibly: topic, source
     d) Alternative names: 'WeeBit', 'WeeBit_readability', 'weebit-corpus'

  3. NEWSELA CORPUS (OPTIONAL - ACCESS MAY BE RESTRICTED)
     Steps:
     a) Search HuggingFace Hub:
        - Query: 'newsela'
        - Check for mirrored versions
     b) Search web:
        - Search: 'Newsela corpus research access'
        - Check: https://newsela.com/research/
     c) Expected structure:
        - Multiple versions of same article at different grade levels (3-12)
        - text: string (article text)
        - level: int (grade level)
        - topic: string
     d) Note: May require institutional access or data request

  4. ONESTOPENGLISH CORPUS
     Steps:
     a) Search HuggingFace Hub:
        - Query: 'onestopenglish'
        - Query: 'one stop english corpus'
     b) Search web:
        - Search: 'OneStopEnglish corpus GitHub'
        - Look for NLP research group repositories
     c) Expected structure:
        - 3 versions of 300 articles (elementary, intermediate, advanced)
        - text: string (article text)
        - level: string ('elementary', 'intermediate', 'advanced')
        - topic: string
     d) Value: Aligned texts at different levels ideal for compression ratio comparison

  PHASE 2: DOWNLOAD AND STANDARDIZE (3 hours)

  For each identified dataset:

  1. Download:
     - HF datasets: Use aii-hf-datasets download script
     - Kaggle: Use Kaggle API
     - Web download: Use requests with documented URL
     - Local files: Load from downloaded CSV/JSON

  2. Load and inspect:
     - Print column names and first 3 rows
     - Check data types and missing values
     - Verify readability scores are numeric

  3. Standardize to JSON schema:
     Output format for each row:
     {
       'text': string,  # The text content
       'readability_score': float,  # Human judgment or converted grade level
       'metadata': {
         'source': string,  # Dataset name
         'original_id': string,  # Original dataset ID if available
         'grade_level': string,  # Original grade level field if available
         'additional_info': dict  # Any additional relevant fields
       }
     }

  4. Conversion rules:
     - If readability_score is grade level (1-12): Keep as float
     - If readability_score is categorical (elementary/intermediate/advanced): Convert to 0/1/2 or map to grade equivalents (4/8/12)
     - If target is standardized score (CommonLit): Keep as float
     - Handle missing values: Drop rows with missing text or readability_score

  5. Validate:
     - Use aii-json skill to validate schema
     - Check all texts are non-empty strings
     - Check all readability_scores are numeric
     - Check for outliers (extreme scores or very short/long texts)

  PHASE 3: CREATE SPLITS (30 minutes)

  For each standardized dataset:
  1. FULL split: All valid samples
     - Save as: {dataset_name}_full.json
     - Use for final evaluation

  2. MINI split: 100 random samples
     - Use stratified sampling if readability_score has distinct groups
     - Save as: {dataset_name}_mini.json
     - Use for development and quick tests

  3. PREVIEW split: 5 samples
     - Select diverse examples (different scores, lengths)
     - Save as: {dataset_name}_preview.json
     - Use for quick inspection of data quality

  PHASE 4: VALIDATION AND OUTPUT (1.5 hours)

  1. Validate all output files:
     - Check JSON validity
     - Verify schema compliance
     - Check file sizes (should be <300MB)

  2. Compute statistics for each dataset:
     - Number of samples
     - Text length statistics (mean, min, max, std)
     - Readability score distribution (mean, min, max, std)
     - Missing values count

  3. Create manifest.json:
     {
       'datasets': [
         {
           'name': 'commonlit_readability',
           'source': 'HuggingFace: commonlitreadabilityprize',
           'samples': 2800,
           'fields': ['text', 'readability_score', 'metadata'],
           'statistics': {...},
           'files': {'full': ..., 'mini': ..., 'preview': ...}
         },
         ...
       ],
       'schema': {...},
       'collection_date': '...',
       'notes': '...'
     }

  4. Output location:
     - Save all files to: /ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/data/
     - Or standard artifact output location

  FALLBACK OPTIONS (if primary datasets unavailable):

  1. If CommonLit not available:
     - Search HF for: 'readability' datasets with human ratings
     - Check: 'wiki_readability', 'caml_readability', 'one-stop-english'
     - Use any dataset with numeric readability scores

  2. If WeeBit not available:
     - Search for: 'school_text', 'graded_text', 'reading_comprehension'
     - Check academic repositories (ETH, Stanford, etc.)

  3. If Newsela not accessible:
     - SKIP (optional dataset)
     - Use OneStopEnglish for multi-level text analysis

  4. If OneStopEnglish not available:
     - Search for: 'aligned_readability', 'multi_level_text'
     - Create synthetic aligned pairs from CommonLit (same topic, different scores)

  TROUBLESHOOTING:

  - HF dataset not loadable: Check 'has_loader_script' and dependencies
  - Kaggle API fails: Verify API credentials are set
  - Web download blocked: Try alternative mirrors or GitHub forks
  - Schema validation fails: Check field names and data types, provide clear error messages
  - File too large: Use streaming download or process in chunks

  SUCCESS CRITERIA:
  - At least 2 datasets successfully collected and standardized
  - At least 1 dataset with explicit human readability ratings (CommonLit preferred)
  - All output files pass JSON schema validation
  - manifest.json created with dataset statistics
  - Total collection time within 6 hour budget
target_num_datasets: 4
</artifact_plan>



<available_resources>
<software_constraints>
- Python only implementation
- Python standard library and all popular PyPI packages available (numpy, pandas, scikit-learn, scipy, matplotlib, requests, etc.)
- Local parallelism encouraged: multiprocessing, asyncio, threading — see aii-parallel-computing skill
- LLM API calls must go through OpenRouter only (no direct OpenAI, Anthropic, etc.)
- **HARD LIMIT**: Maximum $10 USD total spend on LLM API calls (OpenRouter). Track cumulative cost after every call and STOP IMMEDIATELY if approaching this limit. Never exceed this budget under any circumstances.
</software_constraints>

<skills>
Skills are self-contained capabilities with instructions, context, and tools.

- aii-web-tools: Web search (Serper), page/PDF fetch as markdown, regex grep over page/PDF text
- aii-semscholar-bib: Batch-fetch BibTeX from Semantic Scholar
- aii-openrouter-llms: Search and call 300+ LLMs via OpenRouter
- aii-hf-datasets: Search, preview, download HuggingFace datasets
- aii-owid-datasets: Search and load Our World in Data tables
- aii-lean: Compile/verify Lean 4 code, Mathlib search, tactic suggestions
- aii-image-gen: Generate/edit images via Gemini 3 Pro Image (Nano Banana Pro)
- aii-json: Validate JSON against schemas, generate mini/preview variants
- aii-paper-writing: Academic paper structure, bibliography, citations
- aii-paper-to-latex: Assemble LaTeX papers and compile to PDF
- aii-parallel-computing: GPU acceleration, CPU parallelism, async I/O
- aii-python: Python coding standards for experiment scripts
- aii-use-hardware: Detect CPU/RAM/GPU, memory-safe processing
- aii-long-running-tasks: Gradual scaling pattern for long-running tasks
- aii-colab: Google Colab runtime constraints for notebooks
- aii-file-size-limit: Check and split oversized output files
</skills>
</available_resources>

<available_data_sources>
Use the sources appropriate to your task. Read the relevant skill file BEFORE using each source.

- **HuggingFace Hub** (HF) — ML datasets (NLP, vision, tabular, benchmarks)
- **Our World in Data** (OWID) — Global statistics (energy, health, economics, environment, demographics)
- **Alternate methods** — Python/shell (sklearn.datasets, openml, direct URL, APIs, etc.)

If the plan specifies a source or one fits better, use it.
You may combine sources. Use web search (aii-web-tools skill) to research candidates (background, papers, provenance) — NOT to find/download datasets.
</available_data_sources>

<available_domain_handbooks>
Domain handbooks below capture expert knowledge for a specific field — its landscape, prior work, dead ends, evaluation norms, and what counts as a genuinely novel contribution. If one is relevant to your research topic, READ that skill BEFORE proceeding; read the most relevant one(s), or none if none apply. Use it for dataset selection, evaluation metrics, agent orchestration patterns.

- **aii-handbook-auto-multi-agent-llm-systems** — Verified field handbook for multi-agent LLM systems (MAS) research.
</available_domain_handbooks>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<repo_upload_exclusions>
Your finished workspace is published to a public GitHub repo. If it will hold files that should NOT be published — content-addressed caches (e.g. a `cache/` directory of thousands of hash-named files), large transient intermediates, model checkpoints, or scratch downloads — list regex patterns for them in the `upload_ignore_regexes` output field. Each pattern is matched against a path RELATIVE to your workspace root in POSIX form (e.g. `(^|/)cache/`, `(^|/)checkpoints/`). They apply on top of the built-in exclusions; leave the field empty if every workspace file should be published. Do NOT use this to hide real deliverables (code, results, datasets the paper relies on) — only genuine cache/scratch bulk.
</repo_upload_exclusions>

IMPORTANT: Your final response should be at most 300 characters long.

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. For the top 8 datasets, create data.py (uv inline script) that: loads from temp/datasets/, standardizes to exp_sel_data_out.json schema (aii-json skill), extracts all examples per dataset, handles domain requirements, saves to full_data_out.json.

Each data ROW must be a separate example — do NOT create one example per dataset or per fold. Each data point (row, sample, instance) = one example. 500 rows → 500 examples. The output is GROUPED BY DATASET:
```json
{
  "datasets": [
    {
      "dataset": "iris",
      "examples": [
        {"input": "...", "output": "...", "metadata_fold": 2, "metadata_feature_names": [...]},
        ...
      ]
    },
    {
      "dataset": "adult_census",
      "examples": [...]
    }
  ]
}
```
Per-example required fields:
- `input`: input features/text (tabular: JSON string of feature values)
- `output`: target/label (as string)
Per-example optional metadata via `metadata_<name>` fields (flat, not nested object):
- `metadata_fold`: fold assignment (int), `metadata_feature_names`: feature name list, `metadata_task_type`: "classification"/"regression", `metadata_n_classes`: number of classes, `metadata_row_index`: original row index, etc.
Do NOT use `split`, `dataset`, or `context` as per-example fields. Dataset name goes at the group level, metadata goes in `metadata_*` fields.
TODO 2. Run 'uv run data.py' and fix errors. Validate full_data_out.json against exp_sel_data_out.json schema (aii-json skill) — fix errors. Generate preview, mini, full versions with aii-json skill's format script.
TODO 3. Read preview to inspect examples. Choose THE BEST 4 DATASETS based on domain requirements and artifact objective. Be very attentive to meticulously and exhaustively fix any errors in your code.
</todos>
````

### [4] SKILL-INPUT — aii-python · 2026-07-09 01:13:19 UTC

The agent loaded the **aii-python** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-python
description: Python coding standards for experiment and evaluation scripts. Covers environment setup, logging, error handling, and code structure.
---

## Environment Setup

- Python 3.12+
- **NEVER use `pip` or `.venv/bin/pip`** — they are not installed. Use `uv` for ALL package operations:
  ```bash
  uv venv .venv --python=3.12
  source .venv/bin/activate  # or: .venv/bin/python script.py
  uv pip install pandas loguru  # NOT: pip install
  ```
- Create `.toml` file with dependencies, create uv `.venv` and activate it
- NO inline dependencies (no `# /// script` headers)

## Logging

Use `loguru` for all logging. Add a file sink alongside stdout.

```python
from loguru import logger
import sys

logger.remove()  # Remove default handler
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/run.log", rotation="30 MB", level="DEBUG")
```

Rules:
- Log every major step (data loading, processing start/end, results)
- If applicable, log every LLM API call input and output
- Truncate long outputs in logs (add truncation logic for potentially large strings)
- Use `logger.error()` in except blocks (traceback auto-captured)

## Error Handling

- Wrap major operations in try/except blocks
- Use `@logger.catch(reraise=True)` decorator on main functions — without `reraise=True`, the script exits 0 even on uncaught exceptions, hiding failures from downstream consumers
- Use explicit exception types, not bare `except:`
- Never silently swallow exceptions — always log them

```python
@logger.catch(reraise=True)
def main():
    try:
        data = load_data(path)
    except FileNotFoundError:
        logger.error("Data file not found")
        raise
    except json.JSONDecodeError:
        logger.error("Invalid JSON in data file")
        raise
```

## Code Structure

- Use `pathlib.Path` for file operations: `Path("data/input.json").read_text()` not `open(...).read()`
- Use type hints for function signatures
- Use keyword arguments for functions with more than 4 parameters
- No hardcoded paths — derive from script location or accept as arguments

## Script Pattern

Standard pattern for experiment/evaluation scripts:

```python
#!/usr/bin/env python3
"""Brief description of what this script does."""

from loguru import logger
from pathlib import Path
import json
import sys

logger.remove()
logger.add(sys.stdout, level="INFO", format="{time:HH:mm:ss}|{level:<7}|{message}")
logger.add("logs/run.log", rotation="30 MB", level="DEBUG")

@logger.catch(reraise=True)
def main():
    # Load data
    data_path = Path("full_data_out.json")
    logger.info(f"Loading data from {data_path}")
    data = json.loads(data_path.read_text())
    logger.info(f"Loaded {len(data['examples'])} examples")

    # Process
    results = []
    for i, example in enumerate(data["examples"]):
        try:
            result = process(example)
            results.append(result)
        except Exception:
            logger.error(f"Failed on example {i}")
            continue

    # Save output
    output = {"examples": results}
    Path("method_out.json").write_text(json.dumps(output, indent=2))
    logger.info(f"Saved {len(results)} results")

if __name__ == "__main__":
    main()
```
````

### [5] SKILL-INPUT — aii-json · 2026-07-09 01:13:19 UTC

The agent loaded the **aii-json** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-json
description: JSON validation and formatting toolkit. Validate JSON files against schemas for experiment pipelines, and generate full/mini/preview versions of JSON datasets. Use for validating pipeline outputs, checking schema compliance, or creating size-optimized JSON variants.
---

## Contents

- Validating JSON (schema validation against experiment schemas)
- Formatting JSON (generate full/mini/preview versions)

**IMPORTANT - Parallel execution:** GNU `parallel` subshells do NOT inherit `source activate`. Use `export` for variables and **single-quoted** command templates so parallel's subshells can resolve them:
```
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

---

## Validating JSON

Validate JSON files against predefined schemas for experiment-based hypothesis selection, data collection, solution generation, and evaluation.

### Quick Start

1. Read the schema spec you need to adhere to (e.g., `schemas/exp_eval_sol_out.json`)
2. Create your output file following that schema structure
3. Validate:

```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_json_validate_schema.py --format exp_eval_sol_out --file /path/to/eval_out.json
```

### Script: aii_json_validate_schema.py

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_json_validate_schema.py --format exp_eval_sol_out --file /tmp/eval_out.json
```

**Parallel execution (multiple validations):**

IMPORTANT: When validating multiple files, use GNU parallel instead of separate Bash tool calls:
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_json_validate_schema.py" && \
parallel -j 50 -k --group --will-cite '$PY $S --format {1} --file {2}' ::: 'exp_sel_data_out' 'exp_gen_sol_out' 'exp_eval_sol_out' :::+ '/tmp/full_data_out.json' '/tmp/method_out.json' '/tmp/eval_out.json'
```

**Example output (success):**
```
Validating: aii_json_validate_schema.py
Format: exp_eval_sol_out

✓ Validation PASSED
```

**Example output (failure):**
```
Validating: aii_json_validate_schema.py
Format: exp_sel_data_out

✗ Validation FAILED

Errors:
  Path: datasets → 0 → examples → 0
  Error: 'output' is a required property
  Validator: required
```

**Parameters:**

`--format` (required)
- Format type to validate against
- Determines which schema to use

`--file` (required)
- Path to JSON file to validate
- Must be valid JSON
- **Always pass an absolute path.** Relative paths resolve from the
  ability server's CWD (typically ``/ai-inventor/aii_server``), not from
  your agent workspace, so ``data_out/x.json`` will silently look in the
  wrong directory and fail with "Could not load JSON file". The validate
  endpoint also accepts a ``workspace_dir`` arg if you need to keep a
  relative path — pass your workspace path there.

**Tips:**
- Fix errors in your JSON and rerun validation until it passes

### Schema Files

Schemas are stored in `.claude/skills/aii-json/schemas/`:

**Hypothesis Selection & Evaluation:**
- `sel_hypo_out.json` - Hypothesis Selection output (all hypotheses with selected flags)
- `feasibility_eval_all.json` - All hypotheses with feasibility scores
- `feasibility_eval_top.json` - Top 5 most feasible hypotheses
- `novelty_research_one.json` - Single hypothesis novelty research arguments with citations
- `novelty_eval_all.json` - All hypotheses with novelty scores
- `novelty_eval_top.json` - Single best selected hypothesis

**Experiment Pipeline:**
- `exp_sel_data_out.json` - Experiment Data Selection format
- `exp_gen_sol_out.json` - Experiment Solution Generation format
- `exp_eval_sol_out.json` - Experiment Solution Evaluation format

---

## Formatting JSON

Generate three size-optimized versions of a JSON file for efficient development and preview:
- **full**: Identical to original (all data)
- **mini**: First 3 items only (for quick testing)
- **preview**: Mini + all strings truncated to 200 chars (for quick inspection)

### Quick Start

```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_json_format_mini_preview.py --input method_out.json
```

### Script: aii_json_format_mini_preview.py

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_json_format_mini_preview.py --input method_out.json
```

**Parallel execution (multiple files):**

IMPORTANT: When formatting multiple files, use GNU parallel instead of separate Bash tool calls:
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-json" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_json_format_mini_preview.py" && \
parallel -j 50 -k --group --will-cite '$PY $S --input {}' ::: 'full_data_out.json' 'method_out.json' 'eval_out.json'
```

**Example output:**
```
Generated 3 versions:
  Full (50 items): /path/to/full_method_out.json
  Mini (3 items): /path/to/mini_method_out.json
  Preview (3 items, truncated): /path/to/preview_method_out.json
```

**Parameters:**

`--input` (required)
- Path to input JSON file
- Must have a top-level array
- Example: `method_out.json`, `full_data_out.json`

`--output-dir` (optional)
- Output directory for generated files
- Default: same directory as input file
- Files are prefixed with `full_`, `mini_`, `preview_`

**Output Files:**

All three files use the same base name with different prefixes:
- `full_{basename}.json` - Complete dataset (identical to original)
- `mini_{basename}.json` - First 3 array items only
- `preview_{basename}.json` - First 3 items with strings truncated to 200 chars

**Tips:**
- Input JSON must have a top-level array structure
- String truncation is recursive (applies to nested objects and arrays)
- Use preview files for quick inspection without reading large datasets
- Use mini files for developing/testing code before running on full dataset

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then import the `@aii_ability` function from the script and call it directly — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````

### [6] SKILL-INPUT — aii-hf-datasets · 2026-07-09 01:13:19 UTC

The agent loaded the **aii-hf-datasets** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-hf-datasets
description: Searches, previews, and downloads datasets from HuggingFace Hub. Use when user needs machine learning datasets, training data, HuggingFace datasets, dataset discovery, or .parquet/.json exports.
---

## Contents

- Workflow (3-phase dataset discovery)
- Scripts (Search, Preview, Download)

**IMPORTANT - Parallel execution:** GNU `parallel` subshells do NOT inherit `source activate`. Use `export` for variables and **single-quoted** command templates so parallel's subshells can resolve them:
```
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

---

## Workflow: 3-Phase Dataset Discovery

### Phase 1: Search for Datasets
Find datasets with metadata (configs, splits, features, sizes)
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_search_datasets.py --query "sentiment analysis" --limit 5
```

### Phase 2: Preview Dataset (if promising)
Inspect metadata AND sample rows in one call
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_preview_datasets.py openai/gsm8k
```

### Phase 3: Download Dataset (if suitable)
Download after reviewing the preview
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_download_datasets.py openai/gsm8k --config main --split train
```

---

## Scripts

### Search HuggingFace Datasets (aii_hf_search_datasets.py)

Search and discover datasets on HuggingFace Hub.

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_search_datasets.py --query "text classification" --limit 5
```

**Parallel execution (multiple queries):**

IMPORTANT: Use full python path with GNU parallel (venv activate does NOT work in parallel subshells):
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_hf_search_datasets.py" && \
parallel -j 10 -k --group --will-cite '$PY $S --query {} --limit 3' ::: 'sentiment' 'classification' 'translation'
```

**Example output:**
```
Found 5 dataset(s) for query='text classification'

============================================================
Dataset 1: stanfordnlp/imdb
Downloads: 2,500,000 | Likes: 1,234
Description: Large Movie Review Dataset for binary sentiment classification...
Tags: text-classification, en, sentiment-analysis
```

**Result fields per dataset:**

Each entry in ``results`` carries:

- ``id`` / ``downloads`` / ``likes`` / ``tags`` / ``description`` — standard
  HF metadata
- ``has_loader_script`` (bool) — repo ships a top-level ``<repo>.py`` loader.
  ``datasets>=3`` won't run these directly; the dataset is reachable only
  via the Datasets Server's pre-converted parquet shards. Treat as a yellow
  flag.
- ``loadable`` (bool) — **prefer datasets where this is ``True``.** Means
  the dataset is reachable via *some* path: either native parquet (no
  script) or HF auto-converted the script's output to parquet. When
  ``False``, the script needs deps HF can't install (e.g. ``conllu``,
  custom audio decoders) and ``aii_hf_datasets__download_datasets`` will
  fail — pick a different candidate.

**Parameters:**

`--query` (optional)
- Search query string
- Example: `--query "sentiment analysis"`

`--limit` (optional)
- Maximum number of results (default: 5)

`--tags` (optional)
- Filter by tags (comma-separated)
- Format: `category:value`
- Examples: `language:en`, `task_categories:text-classification`

`--sort` (optional)
- Sort by field: `downloads`, `likes` (default: downloads)

**Tips:**
- Search displays full dataset metadata
- Use tags to filter: `--tags "language:en,task_categories:translation"`

---

### Preview HuggingFace Dataset (aii_hf_preview_datasets.py)

Inspect a specific dataset - shows metadata AND sample rows.

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_preview_datasets.py openai/gsm8k --num-rows 5
```

**Parallel execution (multiple datasets):**

IMPORTANT: Use full python path with GNU parallel:
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_hf_preview_datasets.py" && \
parallel -j 10 -k --group --will-cite '$PY $S {} --num-rows 3' ::: 'openai/gsm8k' 'imdb' 'squad'
```

**Example output:**
```
============================================================
Dataset: openai/gsm8k
============================================================
Downloads: 425,109 | Likes: 1,102

Description: GSM8K (Grade School Math 8K) is a dataset of 8.5K high quality
linguistically diverse grade school math word problems...

Configs: main, socratic

--- Sample Rows (train) ---
Columns: question, answer

Row 1:
  question: Natalia sold clips to 48 of her friends in April...
  answer: Natalia sold 48/2 = <<48/2=24>>24 clips in May...
```

**Parameters:**

`dataset_id` (required, positional)
- HuggingFace dataset ID
- Examples: `openai/gsm8k`, `glue`, `imdb`

`--config` (optional)
- Dataset configuration/subset name
- Auto-detects first config if not specified

`--split` (optional)
- Split to preview (default: `train`)

`--num-rows` (optional)
- Number of sample rows (default: 5, max: 20)

**Tips:**
- Use after search to verify data structure
- Streaming mode - doesn't download full dataset

---

### Download HuggingFace Dataset (aii_hf_download_datasets.py)

Download datasets and save to files.

**Example input:**
```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_hf_download_datasets.py openai/gsm8k --config main --split train
```

**Parallel execution (multiple datasets):**

IMPORTANT: Use full python path with GNU parallel. Use `eval {}` pattern when datasets need different flags (e.g. `--config`):
```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-hf-datasets" && \
export PY="$SKILL_DIR/../.ability_client_venv/bin/python" && \
export S="$SKILL_DIR/scripts/aii_hf_download_datasets.py" && \
parallel -j 10 -k --group --will-cite 'eval {}' ::: '$PY $S openai/gsm8k --config main --split train' '$PY $S imdb --split train' '$PY $S squad --split train'
```

**Example output:**
```
Downloaded: openai/gsm8k

  train:
    Rows: 7,473
    Preview: temp/datasets/preview_openai_gsm8k_main_train.json
    Mini: temp/datasets/mini_openai_gsm8k_main_train.json
    Full: temp/datasets/full_openai_gsm8k_main_train.json
```

**Parameters:**

`dataset_id` (required, positional)
- HuggingFace dataset ID
- Examples: `openai/gsm8k`, `imdb`

`--config` (optional)
- Dataset configuration/subset name
- Use preview to see available configs

`--split` (optional)
- Specific split to load (e.g., `train`, `test`)
- If not specified, loads all splits

`--output-dir` (optional)
- Output directory (default: `temp/datasets/`)

**Output files (auto-saved):**
1. **Preview**: `preview_{dataset}_{split}.json` - 3 truncated rows - **READ THIS** for quick inspection
2. **Mini**: `mini_{dataset}_{split}.json` - 3 full rows - for development/testing
3. **Full**: `full_{dataset}_{split}.json` - All rows - **DO NOT READ directly** - use as input path for code

**Tips:**
- Only read preview file directly with Read tool
- Mini and full are input paths for processing code

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then import the `@aii_ability` function from the script and call it directly — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````

### [7] SKILL-INPUT — aii-web-tools · 2026-07-09 01:13:19 UTC

The agent loaded the **aii-web-tools** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-web-tools
description: "Web research toolkit: web search (Serper/Google), web page fetch as markdown (HTML and PDF), and regex grep over full page/PDF text. Use whenever a task needs to search the web, read a page, mine a paper/PDF, verify citations, or extract exact quotes, numbers, or methodology from a URL."
---

## Web tools

You have three web capabilities: **search**, **fetch**, and **grep** (exact
regex extraction over a full page or PDF).

**Pick where they come from, in this order:**

1. **If you have built-in `WebSearch` / `WebFetch` tools, PREFER those over the
   scripts below.** They may be **deferred tools** (listed by name but with
   schemas not yet loaded) — if so, call `ToolSearch("select:WebSearch,WebFetch")`
   ONCE to load them, then use them normally. Do not skip them just because they
   need that one extra load step; they are the preferred path. Pair them with the
   `aii_web_tools__fetch_grep` script below when you need exact text / numbers /
   methodology that a summary would miss, or when reading a PDF.
2. **Only if you have NO built-in `WebSearch` / `WebFetch`** (e.g. the OpenHands
   backend), use the scripts in this skill (below). They are our own
   implementations — Serper.dev for search, html2text + PyMuPDF for fetch, and
   regex grep over the full document text. They work without any built-in web
   tools.

Workflow either way: **search** (discover) → **fetch** (read for the gist) →
**grep** (pull exact details / read PDFs).

---

## Running the scripts

Run every script with the skill's pre-provisioned interpreter (it already has
`requests`, `html2text`, `pymupdf`, `python-dotenv`). Set `PY` once:

```bash
export SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-web-tools"
export PY="$SKILL_DIR/../.ability_client_venv/bin/python"
```

### 1. Search the web (Serper.dev / Google)

```bash
$PY "$SKILL_DIR/scripts/aii_fast_web_search.py" --query "neuro-symbolic FOL translation LLM" --max-results 10
```

Returns ranked title / URL / snippet lines. Use it first to scan the
landscape; snippets are for discovery only — fetch a page before judging it.

### 2. Fetch a page as markdown (HTML or PDF)

```bash
$PY "$SKILL_DIR/scripts/aii_fast_web_fetch.py" fetch --url "https://arxiv.org/abs/2303.11366" --max-chars 10000
```

`--max-chars` caps output (default 10000); `--char-offset N` pages further in.
Handles PDFs transparently via PyMuPDF.

### 3. Grep a page or PDF (exact regex extraction)

```bash
$PY "$SKILL_DIR/scripts/aii_fast_web_fetch.py" grep --url "https://arxiv.org/pdf/2303.11366" --pattern "verbal reinforcement" --max-matches 20 --context-chars 200
```

Returns only the matching sections with surrounding context — the right tool
for exact numbers, table values, methodology, or long PDFs where a summary
would lose the detail. `-i` for case-insensitive.

**Parallelize** independent searches/fetches in one turn; only sequence a
fetch after the search that produced its URL.

---

## Notes

- The scripts call our ability server. If a script prints
  `Ability service not available`, the server is down — say so rather than
  silently improvising a different search method.
- Do **not** hand-roll your own `requests`/scraping for search when these
  tools are available: Serper returns clean Google results and the fetch/grep
  scripts already handle HTML, PDFs, and encoding.
````

### [8] SYSTEM-USER prompt · 2026-07-09 01:28:09 UTC

````
YOUR PREVIOUS SESSION WAS INTERRUPTED: A single operation exceeded the 720s message timeout. Each individual operation must complete within 720s. Do NOT mock, skip, or compromise your execution — still do the real work. Try to make operations run faster if possible. If a command genuinely takes longer than 720s, split it into sequential parts that each complete within the time limit.

Last messages before interruption:
  - [agent_tool_result] terminal: Tool: terminal
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "Search: CommonLit Readability Prize dataset Kaggle human readability ratings\nFound: 5 results\n\n1. CommonLit Readability Prize - Kaggle\n   https://www.kaggle.com/c/commonlitreadabilityprize/data\n   In this compe
  - [agent_tool_result] terminal: Tool: terminal
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "Search: OneStopEnglish corpus readability assessment dataset provenance\nFound: 5 results\n\n1. A new corpus for automatic readability assessment and text ...\n   https://aclanthology.org/W18-0535/\n   by S Vajjala 
  - [agent_tool_result] terminal: Tool: terminal
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "Search: agentlans readability dataset FineWeb-Edu TinyStories grade levels\nFound: 5 results\n\n1. agentlans/readability \u00b7 Datasets at Hugging Face\n   https://huggingface.co/datasets/agentlans/readability\n   
  - [agent_tool_result] terminal: Tool: terminal
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "Search: WeeBit dataset readability grade levels Vajjala\nFound: 5 results\n\n1. On The Applicability of Readability Models to Web Texts\n   https://aclanthology.org/W13-2907.pdf\n   by S Vajjala \u00b7 2013 \u00b7 C
  - [agent_response]: Excellent! I've gathered provenance information. Now let me make decisions on which datasets to KEEP vs DISCARD based on the research. Let me update the todo and start downloading the most suitable datasets.

Based on my research:
- **CommonLit Readability Prize**: Well-established Kaggle competitio
  - [agent_tool_call] task_tracker: Tool: task_tracker
{
  "command": "plan",
  "task_list": [
    {
      "title": "Read and STRICTLY follow these skills: aii-python, aii-long-running-tasks, aii-json, aii-file-size-limit, aii-use-hardware, aii-parallel-computing.",
      "notes": "Read all required skill files before starting dataset
  - [agent_tool_result] task_tracker: Tool: task_tracker
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "Task list has been updated with 5 item(s)."}], "is_error": false, "command": "plan", "task_list": [{"title": "Read and STRICTLY follow these skills: aii-python, aii-long-running-tasks, aii-json, aii-file-size-li
  - [agent_response]: Now let me download the top 4 datasets in parallel. I'll create the temp/datasets directory and download the datasets.
  - [agent_tool_call] terminal: Tool: terminal
{
  "command": "mkdir -p temp/datasets && export SKILL_DIR=\"/ai-inventor/.claude/skills/aii-hf-datasets\" && export PY=\"$SKILL_DIR/../.ability_client_venv/bin/python\" && export S=\"$SKILL_DIR/scripts/aii_hf_download_datasets.py\" && parallel -j 4 -k --group --will-cite '$PY $S {} -
  - [agent_tool_result] terminal: Tool: terminal
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "\u2713 Downloaded: iastate/onestop_english\n\n  train:\n    Error: ArrowInvalid: Parquet file size is 0 bytes\n\n\u2713 Downloaded: agentlans/readability\n\n  test:\n    Error: FileNotFoundError: [Errno 2] Failed to
  - [agent_response]: I successfully downloaded部分 datasets but encountered some errors. Let me check what files were actually downloaded and then download additional datasets. I need to get the WeeBit dataset and possibly the SetFit/onestop_english version. Let me also try to download the datasets that had errors using d
  - [agent_tool_call] terminal: Tool: terminal
{
  "command": "ls -lah temp/datasets/ | head -30",
  "is_input": false,
  "timeout": null,
  "reset": false
}
  - [agent_tool_result] terminal: Tool: terminal
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "total 8.0K\ndrwxr-xr-x 2 root root 4.0K Jul  9 01:21 .\ndrwxr-xr-x 3 root root 4.0K Jul  9 01:21 .."}], "is_error": false, "command": "ls -lah temp/datasets/ | head -30", "exit_code": 0, "timeout": false, "metadata"
  - [agent_response]: The temp/datasets directory is empty, which means the download script didn't save files there. Let me check where the files were actually saved and re-run the downloads with corrected output directory. Let me also try a different approach - directly using the datasets library in Python to download a
  - [agent_tool_call] file_editor: Tool: file_editor
{
  "command": "create",
  "path": "/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/download_datasets.py",
  "file_text": "#!/usr/bin/env python3\n\"\"\"Download and save readability datasets.\"\"\"\n\nfrom loguru import log
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "File created successfully at: /ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/download_datasets.py"}], "is_error": false, "command": "create", "path": "/a
  - [agent_response]: Now let me run the download script to fetch the datasets.
  - [agent_tool_call] terminal: Tool: terminal
{
  "command": "uv run download_datasets.py",
  "is_input": false,
  "timeout": 180.0,
  "reset": false
}
  - [agent_tool_result] terminal: Tool: terminal
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "Using CPython 3.12.13 interpreter at: /usr/local/bin/python3\nCreating virtual environment at: /ai-inventor/.venv\n    Updated https://github.com/anthropics/claude-agent-sdk-python.git (fdee0adc99f46e65ae9d6d029a6f4
  - [status_public_warning]: [PauseEvent]

CONTINUE FOLLOWING THESE INSTRUCTIONS:

<workspace>
Your workspace: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/`:
GOOD: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/file.py`, `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>
<user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>
<artifact_plan>
id: gen_plan_dataset_1_idx1
type: dataset
title: Collect Readability Benchmark Datasets
summary: >-
  Collect and standardize CommonLit Readability Prize, WeeBit, Newsela, and OneStopEnglish datasets with human readability
  judgments for compression-based readability scoring validation. Output standardized JSON with text, readability_score, and
  metadata fields.
runpod_compute_profile: cpu_light
ideal_dataset_criteria: >-
  Datasets must contain: (1) text excerpts suitable for readability assessment (50-2000 words), (2) human readability judgments
  or grade-level labels as numeric scores, (3) sufficient samples (>500) for correlation analysis. Prefer datasets with explicit
  human ratings over proxy measures. All texts should be in English for initial validation. Format should be tabular (CSV,
  JSON, parquet, or HF dataset) for easy standardization. Target datasets: CommonLit (~2800 samples with human ratings), WeeBit
  (~1000+ samples with grade levels), Newsela (multi-level aligned texts), OneStopEnglish (triplets at 3 reading levels).
dataset_search_plan: |-
  EXECUTION PLAN FOR DATASET COLLECTOR:

  PHASE 1: SEARCH AND IDENTIFY DATASETS (1 hour)

  1. COMMONLIT READABILITY PRIZE DATASET (HIGHEST PRIORITY)
     Steps:
     a) Search HuggingFace Hub using aii-hf-datasets skill:
        - Query: 'commonlit readability'
        - Expected result: Dataset with ID like 'commonlitreadabilityprize' or similar
        - Check: 'loadable' status (prefer True), features contain 'text' and 'target'
     b) If not on HF, search web for Kaggle dataset:
        - Search: 'CommonLit Readability Prize Kaggle'
        - Download via Kaggle API: 'kaggle competitions download -c commonlit-readability-prize'
     c) Expected structure:
        - text/excerpt: string (text content)
        - target: float (human readability rating, ~-4 to 4 scale)
        - standard_error: float (optional)
        - id: string (optional)
     d) Document exact dataset ID or download command

  2. WEEBIT DATASET
     Steps:
     a) Search HuggingFace Hub:
        - Query: 'weebit readability'
        - Check for datasets with readability levels
     b) If not on HF, search web:
        - Search: 'WeeBit dataset download GitHub'
        - Look for papers referencing WeeBit with data links
     c) Expected structure:
        - text: string (document text)
        - readability_level: string or int (grade 5-12)
        - Possibly: topic, source
     d) Alternative names: 'WeeBit', 'WeeBit_readability', 'weebit-corpus'

  3. NEWSELA CORPUS (OPTIONAL - ACCESS MAY BE RESTRICTED)
     Steps:
     a) Search HuggingFace Hub:
        - Query: 'newsela'
        - Check for mirrored versions
     b) Search web:
        - Search: 'Newsela corpus research access'
        - Check: https://newsela.com/research/
     c) Expected structure:
        - Multiple versions of same article at different grade levels (3-12)
        - text: string (article text)
        - level: int (grade level)
        - topic: string
     d) Note: May require institutional access or data request

  4. ONESTOPENGLISH CORPUS
     Steps:
     a) Search HuggingFace Hub:
        - Query: 'onestopenglish'
        - Query: 'one stop english corpus'
     b) Search web:
        - Search: 'OneStopEnglish corpus GitHub'
        - Look for NLP research group repositories
     c) Expected structure:
        - 3 versions of 300 articles (elementary, intermediate, advanced)
        - text: string (article text)
        - level: string ('elementary', 'intermediate', 'advanced')
        - topic: string
     d) Value: Aligned texts at different levels ideal for compression ratio comparison

  PHASE 2: DOWNLOAD AND STANDARDIZE (3 hours)

  For each identified dataset:

  1. Download:
     - HF datasets: Use aii-hf-datasets download script
     - Kaggle: Use Kaggle API
     - Web download: Use requests with documented URL
     - Local files: Load from downloaded CSV/JSON

  2. Load and inspect:
     - Print column names and first 3 rows
     - Check data types and missing values
     - Verify readability scores are numeric

  3. Standardize to JSON schema:
     Output format for each row:
     {
       'text': string,  # The text content
       'readability_score': float,  # Human judgment or converted grade level
       'metadata': {
         'source': string,  # Dataset name
         'original_id': string,  # Original dataset ID if available
         'grade_level': string,  # Original grade level field if available
         'additional_info': dict  # Any additional relevant fields
       }
     }

  4. Conversion rules:
     - If readability_score is grade level (1-12): Keep as float
     - If readability_score is categorical (elementary/intermediate/advanced): Convert to 0/1/2 or map to grade equivalents (4/8/12)
     - If target is standardized score (CommonLit): Keep as float
     - Handle missing values: Drop rows with missing text or readability_score

  5. Validate:
     - Use aii-json skill to validate schema
     - Check all texts are non-empty strings
     - Check all readability_scores are numeric
     - Check for outliers (extreme scores or very short/long texts)

  PHASE 3: CREATE SPLITS (30 minutes)

  For each standardized dataset:
  1. FULL split: All valid samples
     - Save as: {dataset_name}_full.json
     - Use for final evaluation

  2. MINI split: 100 random samples
     - Use stratified sampling if readability_score has distinct groups
     - Save as: {dataset_name}_mini.json
     - Use for development and quick tests

  3. PREVIEW split: 5 samples
     - Select diverse examples (different scores, lengths)
     - Save as: {dataset_name}_preview.json
     - Use for quick inspection of data quality

  PHASE 4: VALIDATION AND OUTPUT (1.5 hours)

  1. Validate all output files:
     - Check JSON validity
     - Verify schema compliance
     - Check file sizes (should be <300MB)

  2. Compute statistics for each dataset:
     - Number of samples
     - Text length statistics (mean, min, max, std)
     - Readability score distribution (mean, min, max, std)
     - Missing values count

  3. Create manifest.json:
     {
       'datasets': [
         {
           'name': 'commonlit_readability',
           'source': 'HuggingFace: commonlitreadabilityprize',
           'samples': 2800,
           'fields': ['text', 'readability_score', 'metadata'],
           'statistics': {...},
           'files': {'full': ..., 'mini': ..., 'preview': ...}
         },
         ...
       ],
       'schema': {...},
       'collection_date': '...',
       'notes': '...'
     }

  4. Output location:
     - Save all files to: /ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/data/
     - Or standard artifact output location

  FALLBACK OPTIONS (if primary datasets unavailable):

  1. If CommonLit not available:
     - Search HF for: 'readability' datasets with human ratings
     - Check: 'wiki_readability', 'caml_readability', 'one-stop-english'
     - Use any dataset with numeric readability scores

  2. If WeeBit not available:
     - Search for: 'school_text', 'graded_text', 'reading_comprehension'
     - Check academic repositories (ETH, Stanford, etc.)

  3. If Newsela not accessible:
     - SKIP (optional dataset)
     - Use OneStopEnglish for multi-level text analysis

  4. If OneStopEnglish not available:
     - Search for: 'aligned_readability', 'multi_level_text'
     - Create synthetic aligned pairs from CommonLit (same topic, different scores)

  TROUBLESHOOTING:

  - HF dataset not loadable: Check 'has_loader_script' and dependencies
  - Kaggle API fails: Verify API credentials are set
  - Web download blocked: Try alternative mirrors or GitHub forks
  - Schema validation fails: Check field names and data types, provide clear error messages
  - File too large: Use streaming download or process in chunks

  SUCCESS CRITERIA:
  - At least 2 datasets successfully collected and standardized
  - At least 1 dataset with explicit human readability ratings (CommonLit preferred)
  - All output files pass JSON schema validation
  - manifest.json created with dataset statistics
  - Total collection time within 6 hour budget
target_num_datasets: 4
</artifact_plan>



<available_resources>
<software_constraints>
- Python only implementation
- Python standard library and all popular PyPI packages available (numpy, pandas, scikit-learn, scipy, matplotlib, requests, etc.)
- Local parallelism encouraged: multiprocessing, asyncio, threading — see aii-parallel-computing skill
- LLM API calls must go through OpenRouter only (no direct OpenAI, Anthropic, etc.)
- **HARD LIMIT**: Maximum $10 USD total spend on LLM API calls (OpenRouter). Track cumulative cost after every call and STOP IMMEDIATELY if approaching this limit. Never exceed this budget under any circumstances.
</software_constraints>

<skills>
Skills are self-contained capabilities with instructions, context, and tools.

- aii-web-tools: Web search (Serper), page/PDF fetch as markdown, regex grep over page/PDF text
- aii-semscholar-bib: Batch-fetch BibTeX from Semantic Scholar
- aii-openrouter-llms: Search and call 300+ LLMs via OpenRouter
- aii-hf-datasets: Search, preview, download HuggingFace datasets
- aii-owid-datasets: Search and load Our World in Data tables
- aii-lean: Compile/verify Lean 4 code, Mathlib search, tactic suggestions
- aii-image-gen: Generate/edit images via Gemini 3 Pro Image (Nano Banana Pro)
- aii-json: Validate JSON against schemas, generate mini/preview variants
- aii-paper-writing: Academic paper structure, bibliography, citations
- aii-paper-to-latex: Assemble LaTeX papers and compile to PDF
- aii-parallel-computing: GPU acceleration, CPU parallelism, async I/O
- aii-python: Python coding standards for experiment scripts
- aii-use-hardware: Detect CPU/RAM/GPU, memory-safe processing
- aii-long-running-tasks: Gradual scaling pattern for long-running tasks
- aii-colab: Google Colab runtime constraints for notebooks
- aii-file-size-limit: Check and split oversized output files
</skills>
</available_resources>

<available_data_sources>
Use the sources appropriate to your task. Read the relevant skill file BEFORE using each source.

- **HuggingFace Hub** (HF) — ML datasets (NLP, vision, tabular, benchmarks)
- **Our World in Data** (OWID) — Global statistics (energy, health, economics, environment, demographics)
- **Alternate methods** — Python/shell (sklearn.datasets, openml, direct URL, APIs, etc.)

If the plan specifies a source or one fits better, use it.
You may combine sources. Use web search (aii-web-tools skill) to research candidates (background, papers, provenance) — NOT to find/download datasets.
</available_data_sources>

<available_domain_handbooks>
Domain handbooks below capture expert knowledge for a specific field — its landscape, prior work, dead ends, evaluation norms, and what counts as a genuinely novel contribution. If one is relevant to your research topic, READ that skill BEFORE proceeding; read the most relevant one(s), or none if none apply. Use it for dataset selection, evaluation metrics, agent orchestration patterns.

- **aii-handbook-auto-multi-agent-llm-systems** — Verified field handbook for multi-agent LLM systems (MAS) research.
</available_domain_handbooks>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<repo_upload_exclusions>
Your finished workspace is published to a public GitHub repo. If it will hold files that should NOT be published — content-addressed caches (e.g. a `cache/` directory of thousands of hash-named files), large transient intermediates, model checkpoints, or scratch downloads — list regex patterns for them in the `upload_ignore_regexes` output field. Each pattern is matched against a path RELATIVE to your workspace root in POSIX form (e.g. `(^|/)cache/`, `(^|/)checkpoints/`). They apply on top of the built-in exclusions; leave the field empty if every workspace file should be published. Do NOT use this to hide real deliverables (code, results, datasets the paper relies on) — only genuine cache/scratch bulk.
</repo_upload_exclusions>

IMPORTANT: Your final response should be at most 300 characters long.

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. For the top 8 datasets, create data.py (uv inline script) that: loads from temp/datasets/, standardizes to exp_sel_data_out.json schema (aii-json skill), extracts all examples per dataset, handles domain requirements, saves to full_data_out.json.

Each data ROW must be a separate example — do NOT create one example per dataset or per fold. Each data point (row, sample, instance) = one example. 500 rows → 500 examples. The output is GROUPED BY DATASET:
```json
{
  "datasets": [
    {
      "dataset": "iris",
      "examples": [
        {"input": "...", "output": "...", "metadata_fold": 2, "metadata_feature_names": [...]},
        ...
      ]
    },
    {
      "dataset": "adult_census",
      "examples": [...]
    }
  ]
}
```
Per-example required fields:
- `input`: input features/text (tabular: JSON string of feature values)
- `output`: target/label (as string)
Per-example optional metadata via `metadata_<name>` fields (flat, not nested object):
- `metadata_fold`: fold assignment (int), `metadata_feature_names`: feature name list, `metadata_task_type`: "classification"/"regression", `metadata_n_classes`: number of classes, `metadata_row_index`: original row index, etc.
Do NOT use `split`, `dataset`, or `context` as per-example fields. Dataset name goes at the group level, metadata goes in `metadata_*` fields.
TODO 2. Run 'uv run data.py' and fix errors. Validate full_data_out.json against exp_sel_data_out.json schema (aii-json skill) — fix errors. Generate preview, mini, full versions with aii-json skill's format script.
TODO 3. Read preview to inspect examples. Choose THE BEST 4 DATASETS based on domain requirements and artifact objective. Be very attentive to meticulously and exhaustively fix any errors in your code.
</todos>
````

### [9] SYSTEM-USER prompt · 2026-07-09 01:44:27 UTC

````
YOUR PREVIOUS SESSION WAS INTERRUPTED: A single operation exceeded the 720s message timeout. Each individual operation must complete within 720s. Do NOT mock, skip, or compromise your execution — still do the real work. Try to make operations run faster if possible. If a command genuinely takes longer than 720s, split it into sequential parts that each complete within the time limit.

Last messages before interruption:
  - [agent_tool_result] terminal: Tool: terminal
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "total 18M\n-rw-r--r-- 1 root root  13M Jul  9 01:31 agentlans_readability.json\n-rw-r--r-- 1 root root 856K Jul  9 01:31 commonlit_test.json\n-rw-r--r-- 1 root root 1.3M Jul  9 01:31 commonlit_validation.json\n-rw-r
  - [agent_response]: Good progress! I have 4 datasets downloaded. Now I need to:
1. Download 4 more datasets to reach 8 total
2. Standardize all datasets to the required JSON schema
3. Create the full_data_out.json file

Let me download more datasets. I'll get the WeeBit dataset, SetFit/onestop_english, and a couple mor
  - [agent_tool_call] file_editor: Tool: file_editor
{
  "command": "str_replace",
  "path": "/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/download_datasets.py",
  "file_text": null,
  "old_str": "    # Dataset 4: bogdancazan/wikilarge-text-simplification (use validation sp
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "The file /ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/download_datasets.py has been edited. Here's the result of running `cat -n` on a snippet of /ai-i
  - [agent_response]: Now let me run the updated download script to get the additional 4 datasets.
  - [agent_tool_call] terminal: Tool: terminal
{
  "command": "python3 download_datasets.py 2>&1 | tail -50",
  "is_input": false,
  "timeout": 300.0,
  "reset": false
}
  - [agent_tool_result] terminal: Tool: terminal
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": ""}], "is_error": false, "command": "python3 download_datasets.py 2>&1 | tail -50", "exit_code": -1, "timeout": false, "metadata": {"exit_code": -1, "pid": -1, "username": null, "hostname": null, "working_dir": null,
  - [agent_response]: The command timed out. Let me check what was downloaded and run the additional downloads sequentially to avoid timeout issues.
  - [agent_tool_call] terminal: Tool: terminal
{
  "command": "ls -lh temp/datasets/ 2>&1",
  "is_input": false,
  "timeout": 10.0,
  "reset": false
}
  - [agent_tool_result] terminal: Tool: terminal
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "total 18M\n-rw-r--r-- 1 root root  13M Jul  9 01:33 agentlans_readability.json\n-rw-r--r-- 1 root root 856K Jul  9 01:33 commonlit_test.json\n-rw-r--r-- 1 root root 1.3M Jul  9 01:33 commonlit_validation.json\n-rw-r
  - [agent_response]: Good! I now have 6 datasets downloaded. The script is still running (trying to download the remaining datasets). Let me kill the stuck process and download the remaining datasets one by one with shorter timeouts. Let me create a simpler script that downloads datasets one at a time.
  - [agent_tool_call] terminal: Tool: terminal
{
  "command": "C-c",
  "is_input": true,
  "timeout": null,
  "reset": false
}
  - [agent_tool_result] terminal: Tool: terminal
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "No previous running command to interact with."}], "is_error": true, "command": "C-c", "exit_code": null, "timeout": false, "metadata": {"exit_code": -1, "pid": -1, "username": null, "hostname": null, "working_dir": 
  - [agent_response]: Let me create a simpler, more focused download script that downloads one dataset at a time with proper error handling and timeouts.
  - [agent_tool_call] file_editor: Tool: file_editor
{
  "command": "create",
  "path": "/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/download_remaining.py",
  "file_text": "#!/usr/bin/env python3\n\"\"\"Download remaining datasets one at a time.\"\"\"\n\nfrom loguru import
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "File created successfully at: /ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/download_remaining.py"}], "is_error": false, "command": "create", "path": "/
  - [agent_response]: Now let me run this script to download the remaining 3 datasets sequentially.
  - [agent_tool_call] terminal: Tool: terminal
{
  "command": "python3 download_remaining.py 2>&1",
  "is_input": false,
  "timeout": 300.0,
  "reset": false
}
  - [agent_tool_result] terminal: Tool: terminal
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "01:39:25|INFO   |Downloading deru35/weebit-authors-grouped-by-age...\ngrouped_by_reading_ability_evolution.csv:  33%|\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u2588\u
  - [status_public_warning]: [PauseEvent]

CONTINUE FOLLOWING THESE INSTRUCTIONS:

<workspace>
Your workspace: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/`:
GOOD: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/file.py`, `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>
<user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>
<artifact_plan>
id: gen_plan_dataset_1_idx1
type: dataset
title: Collect Readability Benchmark Datasets
summary: >-
  Collect and standardize CommonLit Readability Prize, WeeBit, Newsela, and OneStopEnglish datasets with human readability
  judgments for compression-based readability scoring validation. Output standardized JSON with text, readability_score, and
  metadata fields.
runpod_compute_profile: cpu_light
ideal_dataset_criteria: >-
  Datasets must contain: (1) text excerpts suitable for readability assessment (50-2000 words), (2) human readability judgments
  or grade-level labels as numeric scores, (3) sufficient samples (>500) for correlation analysis. Prefer datasets with explicit
  human ratings over proxy measures. All texts should be in English for initial validation. Format should be tabular (CSV,
  JSON, parquet, or HF dataset) for easy standardization. Target datasets: CommonLit (~2800 samples with human ratings), WeeBit
  (~1000+ samples with grade levels), Newsela (multi-level aligned texts), OneStopEnglish (triplets at 3 reading levels).
dataset_search_plan: |-
  EXECUTION PLAN FOR DATASET COLLECTOR:

  PHASE 1: SEARCH AND IDENTIFY DATASETS (1 hour)

  1. COMMONLIT READABILITY PRIZE DATASET (HIGHEST PRIORITY)
     Steps:
     a) Search HuggingFace Hub using aii-hf-datasets skill:
        - Query: 'commonlit readability'
        - Expected result: Dataset with ID like 'commonlitreadabilityprize' or similar
        - Check: 'loadable' status (prefer True), features contain 'text' and 'target'
     b) If not on HF, search web for Kaggle dataset:
        - Search: 'CommonLit Readability Prize Kaggle'
        - Download via Kaggle API: 'kaggle competitions download -c commonlit-readability-prize'
     c) Expected structure:
        - text/excerpt: string (text content)
        - target: float (human readability rating, ~-4 to 4 scale)
        - standard_error: float (optional)
        - id: string (optional)
     d) Document exact dataset ID or download command

  2. WEEBIT DATASET
     Steps:
     a) Search HuggingFace Hub:
        - Query: 'weebit readability'
        - Check for datasets with readability levels
     b) If not on HF, search web:
        - Search: 'WeeBit dataset download GitHub'
        - Look for papers referencing WeeBit with data links
     c) Expected structure:
        - text: string (document text)
        - readability_level: string or int (grade 5-12)
        - Possibly: topic, source
     d) Alternative names: 'WeeBit', 'WeeBit_readability', 'weebit-corpus'

  3. NEWSELA CORPUS (OPTIONAL - ACCESS MAY BE RESTRICTED)
     Steps:
     a) Search HuggingFace Hub:
        - Query: 'newsela'
        - Check for mirrored versions
     b) Search web:
        - Search: 'Newsela corpus research access'
        - Check: https://newsela.com/research/
     c) Expected structure:
        - Multiple versions of same article at different grade levels (3-12)
        - text: string (article text)
        - level: int (grade level)
        - topic: string
     d) Note: May require institutional access or data request

  4. ONESTOPENGLISH CORPUS
     Steps:
     a) Search HuggingFace Hub:
        - Query: 'onestopenglish'
        - Query: 'one stop english corpus'
     b) Search web:
        - Search: 'OneStopEnglish corpus GitHub'
        - Look for NLP research group repositories
     c) Expected structure:
        - 3 versions of 300 articles (elementary, intermediate, advanced)
        - text: string (article text)
        - level: string ('elementary', 'intermediate', 'advanced')
        - topic: string
     d) Value: Aligned texts at different levels ideal for compression ratio comparison

  PHASE 2: DOWNLOAD AND STANDARDIZE (3 hours)

  For each identified dataset:

  1. Download:
     - HF datasets: Use aii-hf-datasets download script
     - Kaggle: Use Kaggle API
     - Web download: Use requests with documented URL
     - Local files: Load from downloaded CSV/JSON

  2. Load and inspect:
     - Print column names and first 3 rows
     - Check data types and missing values
     - Verify readability scores are numeric

  3. Standardize to JSON schema:
     Output format for each row:
     {
       'text': string,  # The text content
       'readability_score': float,  # Human judgment or converted grade level
       'metadata': {
         'source': string,  # Dataset name
         'original_id': string,  # Original dataset ID if available
         'grade_level': string,  # Original grade level field if available
         'additional_info': dict  # Any additional relevant fields
       }
     }

  4. Conversion rules:
     - If readability_score is grade level (1-12): Keep as float
     - If readability_score is categorical (elementary/intermediate/advanced): Convert to 0/1/2 or map to grade equivalents (4/8/12)
     - If target is standardized score (CommonLit): Keep as float
     - Handle missing values: Drop rows with missing text or readability_score

  5. Validate:
     - Use aii-json skill to validate schema
     - Check all texts are non-empty strings
     - Check all readability_scores are numeric
     - Check for outliers (extreme scores or very short/long texts)

  PHASE 3: CREATE SPLITS (30 minutes)

  For each standardized dataset:
  1. FULL split: All valid samples
     - Save as: {dataset_name}_full.json
     - Use for final evaluation

  2. MINI split: 100 random samples
     - Use stratified sampling if readability_score has distinct groups
     - Save as: {dataset_name}_mini.json
     - Use for development and quick tests

  3. PREVIEW split: 5 samples
     - Select diverse examples (different scores, lengths)
     - Save as: {dataset_name}_preview.json
     - Use for quick inspection of data quality

  PHASE 4: VALIDATION AND OUTPUT (1.5 hours)

  1. Validate all output files:
     - Check JSON validity
     - Verify schema compliance
     - Check file sizes (should be <300MB)

  2. Compute statistics for each dataset:
     - Number of samples
     - Text length statistics (mean, min, max, std)
     - Readability score distribution (mean, min, max, std)
     - Missing values count

  3. Create manifest.json:
     {
       'datasets': [
         {
           'name': 'commonlit_readability',
           'source': 'HuggingFace: commonlitreadabilityprize',
           'samples': 2800,
           'fields': ['text', 'readability_score', 'metadata'],
           'statistics': {...},
           'files': {'full': ..., 'mini': ..., 'preview': ...}
         },
         ...
       ],
       'schema': {...},
       'collection_date': '...',
       'notes': '...'
     }

  4. Output location:
     - Save all files to: /ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/data/
     - Or standard artifact output location

  FALLBACK OPTIONS (if primary datasets unavailable):

  1. If CommonLit not available:
     - Search HF for: 'readability' datasets with human ratings
     - Check: 'wiki_readability', 'caml_readability', 'one-stop-english'
     - Use any dataset with numeric readability scores

  2. If WeeBit not available:
     - Search for: 'school_text', 'graded_text', 'reading_comprehension'
     - Check academic repositories (ETH, Stanford, etc.)

  3. If Newsela not accessible:
     - SKIP (optional dataset)
     - Use OneStopEnglish for multi-level text analysis

  4. If OneStopEnglish not available:
     - Search for: 'aligned_readability', 'multi_level_text'
     - Create synthetic aligned pairs from CommonLit (same topic, different scores)

  TROUBLESHOOTING:

  - HF dataset not loadable: Check 'has_loader_script' and dependencies
  - Kaggle API fails: Verify API credentials are set
  - Web download blocked: Try alternative mirrors or GitHub forks
  - Schema validation fails: Check field names and data types, provide clear error messages
  - File too large: Use streaming download or process in chunks

  SUCCESS CRITERIA:
  - At least 2 datasets successfully collected and standardized
  - At least 1 dataset with explicit human readability ratings (CommonLit preferred)
  - All output files pass JSON schema validation
  - manifest.json created with dataset statistics
  - Total collection time within 6 hour budget
target_num_datasets: 4
</artifact_plan>



<available_resources>
<software_constraints>
- Python only implementation
- Python standard library and all popular PyPI packages available (numpy, pandas, scikit-learn, scipy, matplotlib, requests, etc.)
- Local parallelism encouraged: multiprocessing, asyncio, threading — see aii-parallel-computing skill
- LLM API calls must go through OpenRouter only (no direct OpenAI, Anthropic, etc.)
- **HARD LIMIT**: Maximum $10 USD total spend on LLM API calls (OpenRouter). Track cumulative cost after every call and STOP IMMEDIATELY if approaching this limit. Never exceed this budget under any circumstances.
</software_constraints>

<skills>
Skills are self-contained capabilities with instructions, context, and tools.

- aii-web-tools: Web search (Serper), page/PDF fetch as markdown, regex grep over page/PDF text
- aii-semscholar-bib: Batch-fetch BibTeX from Semantic Scholar
- aii-openrouter-llms: Search and call 300+ LLMs via OpenRouter
- aii-hf-datasets: Search, preview, download HuggingFace datasets
- aii-owid-datasets: Search and load Our World in Data tables
- aii-lean: Compile/verify Lean 4 code, Mathlib search, tactic suggestions
- aii-image-gen: Generate/edit images via Gemini 3 Pro Image (Nano Banana Pro)
- aii-json: Validate JSON against schemas, generate mini/preview variants
- aii-paper-writing: Academic paper structure, bibliography, citations
- aii-paper-to-latex: Assemble LaTeX papers and compile to PDF
- aii-parallel-computing: GPU acceleration, CPU parallelism, async I/O
- aii-python: Python coding standards for experiment scripts
- aii-use-hardware: Detect CPU/RAM/GPU, memory-safe processing
- aii-long-running-tasks: Gradual scaling pattern for long-running tasks
- aii-colab: Google Colab runtime constraints for notebooks
- aii-file-size-limit: Check and split oversized output files
</skills>
</available_resources>

<available_data_sources>
Use the sources appropriate to your task. Read the relevant skill file BEFORE using each source.

- **HuggingFace Hub** (HF) — ML datasets (NLP, vision, tabular, benchmarks)
- **Our World in Data** (OWID) — Global statistics (energy, health, economics, environment, demographics)
- **Alternate methods** — Python/shell (sklearn.datasets, openml, direct URL, APIs, etc.)

If the plan specifies a source or one fits better, use it.
You may combine sources. Use web search (aii-web-tools skill) to research candidates (background, papers, provenance) — NOT to find/download datasets.
</available_data_sources>

<available_domain_handbooks>
Domain handbooks below capture expert knowledge for a specific field — its landscape, prior work, dead ends, evaluation norms, and what counts as a genuinely novel contribution. If one is relevant to your research topic, READ that skill BEFORE proceeding; read the most relevant one(s), or none if none apply. Use it for dataset selection, evaluation metrics, agent orchestration patterns.

- **aii-handbook-auto-multi-agent-llm-systems** — Verified field handbook for multi-agent LLM systems (MAS) research.
</available_domain_handbooks>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<repo_upload_exclusions>
Your finished workspace is published to a public GitHub repo. If it will hold files that should NOT be published — content-addressed caches (e.g. a `cache/` directory of thousands of hash-named files), large transient intermediates, model checkpoints, or scratch downloads — list regex patterns for them in the `upload_ignore_regexes` output field. Each pattern is matched against a path RELATIVE to your workspace root in POSIX form (e.g. `(^|/)cache/`, `(^|/)checkpoints/`). They apply on top of the built-in exclusions; leave the field empty if every workspace file should be published. Do NOT use this to hide real deliverables (code, results, datasets the paper relies on) — only genuine cache/scratch bulk.
</repo_upload_exclusions>

IMPORTANT: Your final response should be at most 300 characters long.

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. For the top 8 datasets, create data.py (uv inline script) that: loads from temp/datasets/, standardizes to exp_sel_data_out.json schema (aii-json skill), extracts all examples per dataset, handles domain requirements, saves to full_data_out.json.

Each data ROW must be a separate example — do NOT create one example per dataset or per fold. Each data point (row, sample, instance) = one example. 500 rows → 500 examples. The output is GROUPED BY DATASET:
```json
{
  "datasets": [
    {
      "dataset": "iris",
      "examples": [
        {"input": "...", "output": "...", "metadata_fold": 2, "metadata_feature_names": [...]},
        ...
      ]
    },
    {
      "dataset": "adult_census",
      "examples": [...]
    }
  ]
}
```
Per-example required fields:
- `input`: input features/text (tabular: JSON string of feature values)
- `output`: target/label (as string)
Per-example optional metadata via `metadata_<name>` fields (flat, not nested object):
- `metadata_fold`: fold assignment (int), `metadata_feature_names`: feature name list, `metadata_task_type`: "classification"/"regression", `metadata_n_classes`: number of classes, `metadata_row_index`: original row index, etc.
Do NOT use `split`, `dataset`, or `context` as per-example fields. Dataset name goes at the group level, metadata goes in `metadata_*` fields.
TODO 2. Run 'uv run data.py' and fix errors. Validate full_data_out.json against exp_sel_data_out.json schema (aii-json skill) — fix errors. Generate preview, mini, full versions with aii-json skill's format script.
TODO 3. Read preview to inspect examples. Choose THE BEST 4 DATASETS based on domain requirements and artifact objective. Be very attentive to meticulously and exhaustively fix any errors in your code.
</todos>
````

### [10] SYSTEM-USER prompt · 2026-07-09 01:47:07 UTC

````
<workspace>
Your workspace: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/`:
GOOD: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/file.py`, `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>
<user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>
<artifact_plan>
id: gen_plan_dataset_1_idx1
type: dataset
title: Collect Readability Benchmark Datasets
summary: >-
  Collect and standardize CommonLit Readability Prize, WeeBit, Newsela, and OneStopEnglish datasets with human readability
  judgments for compression-based readability scoring validation. Output standardized JSON with text, readability_score, and
  metadata fields.
runpod_compute_profile: cpu_light
ideal_dataset_criteria: >-
  Datasets must contain: (1) text excerpts suitable for readability assessment (50-2000 words), (2) human readability judgments
  or grade-level labels as numeric scores, (3) sufficient samples (>500) for correlation analysis. Prefer datasets with explicit
  human ratings over proxy measures. All texts should be in English for initial validation. Format should be tabular (CSV,
  JSON, parquet, or HF dataset) for easy standardization. Target datasets: CommonLit (~2800 samples with human ratings), WeeBit
  (~1000+ samples with grade levels), Newsela (multi-level aligned texts), OneStopEnglish (triplets at 3 reading levels).
dataset_search_plan: |-
  EXECUTION PLAN FOR DATASET COLLECTOR:

  PHASE 1: SEARCH AND IDENTIFY DATASETS (1 hour)

  1. COMMONLIT READABILITY PRIZE DATASET (HIGHEST PRIORITY)
     Steps:
     a) Search HuggingFace Hub using aii-hf-datasets skill:
        - Query: 'commonlit readability'
        - Expected result: Dataset with ID like 'commonlitreadabilityprize' or similar
        - Check: 'loadable' status (prefer True), features contain 'text' and 'target'
     b) If not on HF, search web for Kaggle dataset:
        - Search: 'CommonLit Readability Prize Kaggle'
        - Download via Kaggle API: 'kaggle competitions download -c commonlit-readability-prize'
     c) Expected structure:
        - text/excerpt: string (text content)
        - target: float (human readability rating, ~-4 to 4 scale)
        - standard_error: float (optional)
        - id: string (optional)
     d) Document exact dataset ID or download command

  2. WEEBIT DATASET
     Steps:
     a) Search HuggingFace Hub:
        - Query: 'weebit readability'
        - Check for datasets with readability levels
     b) If not on HF, search web:
        - Search: 'WeeBit dataset download GitHub'
        - Look for papers referencing WeeBit with data links
     c) Expected structure:
        - text: string (document text)
        - readability_level: string or int (grade 5-12)
        - Possibly: topic, source
     d) Alternative names: 'WeeBit', 'WeeBit_readability', 'weebit-corpus'

  3. NEWSELA CORPUS (OPTIONAL - ACCESS MAY BE RESTRICTED)
     Steps:
     a) Search HuggingFace Hub:
        - Query: 'newsela'
        - Check for mirrored versions
     b) Search web:
        - Search: 'Newsela corpus research access'
        - Check: https://newsela.com/research/
     c) Expected structure:
        - Multiple versions of same article at different grade levels (3-12)
        - text: string (article text)
        - level: int (grade level)
        - topic: string
     d) Note: May require institutional access or data request

  4. ONESTOPENGLISH CORPUS
     Steps:
     a) Search HuggingFace Hub:
        - Query: 'onestopenglish'
        - Query: 'one stop english corpus'
     b) Search web:
        - Search: 'OneStopEnglish corpus GitHub'
        - Look for NLP research group repositories
     c) Expected structure:
        - 3 versions of 300 articles (elementary, intermediate, advanced)
        - text: string (article text)
        - level: string ('elementary', 'intermediate', 'advanced')
        - topic: string
     d) Value: Aligned texts at different levels ideal for compression ratio comparison

  PHASE 2: DOWNLOAD AND STANDARDIZE (3 hours)

  For each identified dataset:

  1. Download:
     - HF datasets: Use aii-hf-datasets download script
     - Kaggle: Use Kaggle API
     - Web download: Use requests with documented URL
     - Local files: Load from downloaded CSV/JSON

  2. Load and inspect:
     - Print column names and first 3 rows
     - Check data types and missing values
     - Verify readability scores are numeric

  3. Standardize to JSON schema:
     Output format for each row:
     {
       'text': string,  # The text content
       'readability_score': float,  # Human judgment or converted grade level
       'metadata': {
         'source': string,  # Dataset name
         'original_id': string,  # Original dataset ID if available
         'grade_level': string,  # Original grade level field if available
         'additional_info': dict  # Any additional relevant fields
       }
     }

  4. Conversion rules:
     - If readability_score is grade level (1-12): Keep as float
     - If readability_score is categorical (elementary/intermediate/advanced): Convert to 0/1/2 or map to grade equivalents (4/8/12)
     - If target is standardized score (CommonLit): Keep as float
     - Handle missing values: Drop rows with missing text or readability_score

  5. Validate:
     - Use aii-json skill to validate schema
     - Check all texts are non-empty strings
     - Check all readability_scores are numeric
     - Check for outliers (extreme scores or very short/long texts)

  PHASE 3: CREATE SPLITS (30 minutes)

  For each standardized dataset:
  1. FULL split: All valid samples
     - Save as: {dataset_name}_full.json
     - Use for final evaluation

  2. MINI split: 100 random samples
     - Use stratified sampling if readability_score has distinct groups
     - Save as: {dataset_name}_mini.json
     - Use for development and quick tests

  3. PREVIEW split: 5 samples
     - Select diverse examples (different scores, lengths)
     - Save as: {dataset_name}_preview.json
     - Use for quick inspection of data quality

  PHASE 4: VALIDATION AND OUTPUT (1.5 hours)

  1. Validate all output files:
     - Check JSON validity
     - Verify schema compliance
     - Check file sizes (should be <300MB)

  2. Compute statistics for each dataset:
     - Number of samples
     - Text length statistics (mean, min, max, std)
     - Readability score distribution (mean, min, max, std)
     - Missing values count

  3. Create manifest.json:
     {
       'datasets': [
         {
           'name': 'commonlit_readability',
           'source': 'HuggingFace: commonlitreadabilityprize',
           'samples': 2800,
           'fields': ['text', 'readability_score', 'metadata'],
           'statistics': {...},
           'files': {'full': ..., 'mini': ..., 'preview': ...}
         },
         ...
       ],
       'schema': {...},
       'collection_date': '...',
       'notes': '...'
     }

  4. Output location:
     - Save all files to: /ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/data/
     - Or standard artifact output location

  FALLBACK OPTIONS (if primary datasets unavailable):

  1. If CommonLit not available:
     - Search HF for: 'readability' datasets with human ratings
     - Check: 'wiki_readability', 'caml_readability', 'one-stop-english'
     - Use any dataset with numeric readability scores

  2. If WeeBit not available:
     - Search for: 'school_text', 'graded_text', 'reading_comprehension'
     - Check academic repositories (ETH, Stanford, etc.)

  3. If Newsela not accessible:
     - SKIP (optional dataset)
     - Use OneStopEnglish for multi-level text analysis

  4. If OneStopEnglish not available:
     - Search for: 'aligned_readability', 'multi_level_text'
     - Create synthetic aligned pairs from CommonLit (same topic, different scores)

  TROUBLESHOOTING:

  - HF dataset not loadable: Check 'has_loader_script' and dependencies
  - Kaggle API fails: Verify API credentials are set
  - Web download blocked: Try alternative mirrors or GitHub forks
  - Schema validation fails: Check field names and data types, provide clear error messages
  - File too large: Use streaming download or process in chunks

  SUCCESS CRITERIA:
  - At least 2 datasets successfully collected and standardized
  - At least 1 dataset with explicit human readability ratings (CommonLit preferred)
  - All output files pass JSON schema validation
  - manifest.json created with dataset statistics
  - Total collection time within 6 hour budget
target_num_datasets: 4
</artifact_plan>



<available_resources>
<software_constraints>
- Python only implementation
- Python standard library and all popular PyPI packages available (numpy, pandas, scikit-learn, scipy, matplotlib, requests, etc.)
- Local parallelism encouraged: multiprocessing, asyncio, threading — see aii-parallel-computing skill
- LLM API calls must go through OpenRouter only (no direct OpenAI, Anthropic, etc.)
- **HARD LIMIT**: Maximum $10 USD total spend on LLM API calls (OpenRouter). Track cumulative cost after every call and STOP IMMEDIATELY if approaching this limit. Never exceed this budget under any circumstances.
</software_constraints>

<skills>
Skills are self-contained capabilities with instructions, context, and tools.

- aii-web-tools: Web search (Serper), page/PDF fetch as markdown, regex grep over page/PDF text
- aii-semscholar-bib: Batch-fetch BibTeX from Semantic Scholar
- aii-openrouter-llms: Search and call 300+ LLMs via OpenRouter
- aii-hf-datasets: Search, preview, download HuggingFace datasets
- aii-owid-datasets: Search and load Our World in Data tables
- aii-lean: Compile/verify Lean 4 code, Mathlib search, tactic suggestions
- aii-image-gen: Generate/edit images via Gemini 3 Pro Image (Nano Banana Pro)
- aii-json: Validate JSON against schemas, generate mini/preview variants
- aii-paper-writing: Academic paper structure, bibliography, citations
- aii-paper-to-latex: Assemble LaTeX papers and compile to PDF
- aii-parallel-computing: GPU acceleration, CPU parallelism, async I/O
- aii-python: Python coding standards for experiment scripts
- aii-use-hardware: Detect CPU/RAM/GPU, memory-safe processing
- aii-long-running-tasks: Gradual scaling pattern for long-running tasks
- aii-colab: Google Colab runtime constraints for notebooks
- aii-file-size-limit: Check and split oversized output files
</skills>
</available_resources>

<available_data_sources>
Use the sources appropriate to your task. Read the relevant skill file BEFORE using each source.

- **HuggingFace Hub** (HF) — ML datasets (NLP, vision, tabular, benchmarks)
- **Our World in Data** (OWID) — Global statistics (energy, health, economics, environment, demographics)
- **Alternate methods** — Python/shell (sklearn.datasets, openml, direct URL, APIs, etc.)

If the plan specifies a source or one fits better, use it.
You may combine sources. Use web search (aii-web-tools skill) to research candidates (background, papers, provenance) — NOT to find/download datasets.
</available_data_sources>

<available_domain_handbooks>
Domain handbooks below capture expert knowledge for a specific field — its landscape, prior work, dead ends, evaluation norms, and what counts as a genuinely novel contribution. If one is relevant to your research topic, READ that skill BEFORE proceeding; read the most relevant one(s), or none if none apply. Use it for dataset selection, evaluation metrics, agent orchestration patterns.

- **aii-handbook-auto-multi-agent-llm-systems** — Verified field handbook for multi-agent LLM systems (MAS) research.
</available_domain_handbooks>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<repo_upload_exclusions>
Your finished workspace is published to a public GitHub repo. If it will hold files that should NOT be published — content-addressed caches (e.g. a `cache/` directory of thousands of hash-named files), large transient intermediates, model checkpoints, or scratch downloads — list regex patterns for them in the `upload_ignore_regexes` output field. Each pattern is matched against a path RELATIVE to your workspace root in POSIX form (e.g. `(^|/)cache/`, `(^|/)checkpoints/`). They apply on top of the built-in exclusions; leave the field empty if every workspace file should be published. Do NOT use this to hide real deliverables (code, results, datasets the paper relies on) — only genuine cache/scratch bulk.
</repo_upload_exclusions>

IMPORTANT: Your final response should be at most 300 characters long.

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Update data.py to only include the chosen 4 datasets and generate full_data_out.json. Re-run to generate full_data_out.json. Validate output format with aii-json skill and fix any errors. Generate full, mini, and preview versions with aii-json skill's format script using `--input full_data_out.json` (creates full_full_data_out.json, mini_full_data_out.json, preview_full_data_out.json — rename to full_data_out.json, mini_data_out.json, preview_data_out.json).
TODO 2. Verify full_data_out.json, preview_data_out.json, and mini_data_out.json exist in your workspace (see <workspace>) and contain correct data.
TODO 3. Apply aii-file-size-limit skill's file size check procedure (100MB limit) to full_data_out.json.
TODO 4. Ensure a `pyproject.toml` exists in your workspace with ALL dependencies pinned to the exact versions installed in your .venv (run `.venv/bin/pip freeze` to get them). This is required for reproducibility. The [project] section must include name, version, requires-python, and a dependencies list with pinned versions (e.g. `numpy==2.0.2`, not `numpy>=2.0`).
</todos>

---

Output the result as JSON to: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "DatasetExpectedFiles": {
      "description": "All expected output files from dataset artifact.",
      "properties": {
        "script": {
          "description": "Path to data.py script. Example: 'data.py'",
          "title": "Script",
          "type": "string"
        },
        "datasets": {
          "description": "Dataset file groups \u2014 one per dataset, each with full/mini/preview variants",
          "items": {
            "$ref": "#/$defs/DatasetFileSet"
          },
          "title": "Datasets",
          "type": "array"
        }
      },
      "required": [
        "script",
        "datasets"
      ],
      "title": "DatasetExpectedFiles",
      "type": "object"
    },
    "DatasetFileSet": {
      "description": "One dataset's three required output variants.",
      "properties": {
        "full": {
          "description": "Full dataset JSON file(s). Single file or split files. Example: ['full_data_out.json'] or ['full_data_out/full_data_out_1.json', 'full_data_out/full_data_out_2.json']",
          "items": {
            "type": "string"
          },
          "title": "Full",
          "type": "array"
        },
        "mini": {
          "description": "Mini dataset JSON file path (3 examples). Example: 'mini_data_out.json'",
          "title": "Mini",
          "type": "string"
        },
        "preview": {
          "description": "Preview dataset JSON file path (10 examples). Example: 'preview_data_out.json'",
          "title": "Preview",
          "type": "string"
        }
      },
      "required": [
        "full",
        "mini",
        "preview"
      ],
      "title": "DatasetFileSet",
      "type": "object"
    }
  },
  "description": "Dataset artifact \u2014 structured output + file metadata.\n\nFinds, evaluates, and prepares datasets for research experiments.\nProduces data.py and full_data_out.json files.",
  "properties": {
    "title": {
      "default": "",
      "description": "Artifact title in plain, everyday language \u2014 short and jargon-free so a non-expert grasps it at a glance and it fits the run visualizations. Aim for about 4-8 words (~40 characters); describe the content, not a status.",
      "maxLength": 90,
      "minLength": 12,
      "title": "Title",
      "type": "string"
    },
    "layman_summary": {
      "default": "",
      "description": "One-sentence plain-language summary of what this artifact does, accessible to non-experts. Used only in the per-artifact README, not in downstream prompts.",
      "maxLength": 250,
      "minLength": 80,
      "title": "Layman Summary",
      "type": "string"
    },
    "summary": {
      "default": "",
      "description": "Summary for downstream artifacts: what this artifact provides",
      "maxLength": 5000,
      "minLength": 500,
      "title": "Summary",
      "type": "string"
    },
    "out_expected_files": {
      "$ref": "#/$defs/DatasetExpectedFiles",
      "description": "All output files you created. Must include data.py script plus dataset file groups (full/mini/preview variants)."
    },
    "upload_ignore_regexes": {
      "description": "Regex patterns for workspace paths that must NOT be published to the GitHub repo, matched against each file's path relative to this artifact's workspace root (POSIX form, e.g. 'cache/abc.json'). Applied ON TOP OF the deploy step's built-in exclusions. Use this for executor-specific caches, large transient intermediates, or content-addressed blob stores (e.g. a cache/ dir of thousands of hash-named files) that would bloat the repo. Examples: ['(^|/)cache/', '(^|/)\\\\.weight_cache/', '(^|/)checkpoints/']. Leave empty if every workspace file should be published.",
      "items": {
        "type": "string"
      },
      "title": "Upload Ignore Regexes",
      "type": "array"
    }
  },
  "required": [
    "out_expected_files"
  ],
  "title": "DatasetArtifact",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1/.sdk_openhands_agent_struct_out.json`.
````
