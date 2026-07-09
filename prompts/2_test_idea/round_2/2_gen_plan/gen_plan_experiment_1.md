# gen_plan_experiment_1 — test_idea

> Phase: `invention_loop` · round 2 · `gen_plan`
> Run: `run_QCM8yilmghRH` — Why Compression Ratio Fails as a Readability Metric: A Systematic Evaluation on Benchmark Datasets
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_plan_experiment_1` (sdk_openhands_agent)

### [1] SYSTEM-USER prompt · 2026-07-09 02:17:44 UTC

````
<hypothesis>
kind: hypothesis
title: Readability as Text Compressibility
hypothesis: >-
  Text readability can be scored using the compression ratio (compressed size / original size) of the text using standard
  lossless compression algorithms (e.g., gzip, LZMA). The hypothesis is that more readable texts have lower compression ratios
  because they contain more predictable patterns (redundancy) that compression algorithms exploit. This hypothesis requires
  validation on real benchmark datasets with human readability judgments, as initial evaluation on synthetic data shows strong
  correlations (Spearman r = -0.90 for LZMA) but may overestimate real-world performance. If validated on benchmarks like
  CommonLit (expected correlation range: Pearson r = 0.3-0.7 based on literature), compression ratio would offer a training-free,
  interpretable readability metric that captures text redundancy patterns distinct from traditional surface features (word
  length, sentence length). The method's theoretical language-agnosticism remains to be empirically verified.
motivation: >-
  Current readability formulas (Flesch-Kincaid, SMOG) rely on superficial features (word length, sentence length) that don't
  capture deeper semantic predictability. ML approaches require training data and lack interpretability. A compression-based
  metric would be: (1) training-free (zero-shot), (2) interpretable (grounded in information theory), (3) language-agnostic
  (works for any language with redundant patterns), and (4) extremely simple to compute (built-in compression libraries).
assumptions:
- >-
  Readable text has higher redundancy (more predictable patterns) than difficult text
- >-
  Lossless compression algorithms approximate Kolmogorov complexity well enough for practical readability assessment
- >-
  Compression ratio captures a different signal than traditional readability formulas (not just surface features like word/sentence
  length)
- >-
  The metric generalizes across text types (narrative, expository, technical) and languages
- >-
  Compression ratio is not trivially correlated with text length (the signal holds for texts of similar length)
investigation_approach: >-
  1. Compute compression ratios for texts with known readability scores (CommonLit Readability dataset). 2. Calculate correlation
  between compression ratio and human readability ratings. 3. Compare against traditional formulas (Flesch-Kincaid, SMOG)
  and ML baselines (BERT-based). 4. Test language agnosticism on non-English texts. 5. Ablate: test different compressors
  (gzip, LZMA, bz2) and text granularities (char-level vs word-level normalization).
success_criteria: >-
  The compression-ratio metric achieves Pearson correlation r > 0.65 with human readability judgments on standard benchmarks
  (CommonLit, WeeBit), outperforming or matching traditional formulas while being training-free. Ablation shows the signal
  is distinct from surface features (word length etc.) via regression controlling for traditional metrics.
related_works:
- >-
  Traditional readability formulas (Flesch-Kincaid, SMOG, ARI): Use surface features (syllables, sentence length). Our method
  uses no linguistic features—only compressibility, which captures deeper predictability patterns.
- >-
  Beneventano et al. 'Less is More: Parameter-Free Text Classification with Gzip' (2022): Uses gzip + KNN for text classification.
  We apply compression ratio directly as a continuous readability score, not for discrete classification, and provide information-theoretic
  justification.
- >-
  Martinc et al. 'Supervised and Unsupervised Neural Approaches to Text Readability' (2021): Uses neural embeddings + classifiers.
  Our method is unsupervised, training-free, and interpretable.
- >-
  Coh-Metrix: Uses linguistic features (cohesion, syntax, etc.). Our method uses only compression—a single number—making it
  radically simpler.
inspiration: >-
  Kolmogorov Complexity (Algorithmic Information Theory): The core idea that 'complex' strings are hard to compress. If a
  text is easy to read, its meaning is 'simple' in an information-theoretic sense—it has patterns that can be compressed.
  This connects readability to the mathematical notion of complexity, not just linguistic surface features. Also inspired
  by econophysics: using simple physical/mathematical measures for complex human phenomena.
terms:
- term: Compression ratio
  definition: >-
    The ratio of compressed size to original size when applying a lossless compression algorithm. Lower ratios indicate higher
    redundancy/predictability.
- term: Kolmogorov complexity
  definition: >-
    The length of the shortest computer program that can produce a given string. Approximation: compression algorithms estimate
    this by finding repeated patterns.
- term: Lossless compression
  definition: >-
    Data compression where the original data can be perfectly reconstructed from the compressed data (no information loss).
- term: Zero-shot
  definition: >-
    A method that works without task-specific training data. The compression-ratio metric requires no readability-labeled
    training examples.
summary: >-
  We propose scoring text readability using only the compression ratio from standard algorithms (gzip/LZMA). The hypothesis
  is that readable text is more compressible because it has predictable patterns, while difficult text approximates random
  data. This yields a training-free, interpretable, language-agnostic readability metric.
_relation_rationale: >-
  Refining scope: require real-data validation, weaken claims per reviewer feedback, set realistic success criteria
_confidence_delta: decreased
_key_changes:
- >-
  Added explicit requirement for real-benchmark validation (CommonLit, OneStopEnglish) as critical next step—synthetic data
  evaluation is insufficient
- >-
  Set realistic success criteria: Pearson r > 0.4 on real data (not r > 0.65 as before), acknowledging that readability correlations
  are typically 0.3-0.7 even for strong methods
- >-
  Weakened language-agnostic claim: now 'potentially language-agnostic, requires empirical verification' instead of stated
  as established fact
- >-
  Revised novelty framing: acknowledged that compression-text property link is established (Beneventano et al., Cilibrasi
  & Vitányi), our contribution is systematic readability evaluation
- >-
  Added null-result framing: if real-data correlations < 0.3, hypothesis fails but null result is still valid contribution
- >-
  Updated assumptions to reflect uncertainty about real-world performance based on reviewer feedback
- >-
  Made investigation approach concrete: specify using already-collected datasets (art_QwBDxq5baS6t) for real-data validation
relation_type: evolution
</hypothesis>

<available_domain_handbooks>
Domain handbooks below capture expert knowledge for a specific field — its landscape, prior work, dead ends, evaluation norms, and what counts as a genuinely novel contribution. If one is relevant to your research topic, READ that skill BEFORE proceeding; read the most relevant one(s), or none if none apply. Use it for the methods, proper baselines, and evaluation this field demands.

- **aii-handbook-auto-multi-agent-llm-systems** — Verified field handbook for multi-agent LLM systems (MAS) research.
</available_domain_handbooks>

<artifact_direction>
Make this direction concrete and actionable. Keep the same type and respect dependencies.

id: experiment_iter2_dir1
type: experiment
objective: >-
  Evaluate compression ratio on real readability benchmarks and compare against traditional formulas with proper statistical
  rigor
approach: >-
  Implement and run compression ratio evaluation on the 4 real datasets from art_QwBDxq5baS6t: (1) CommonLit test set (473
  examples with human readability ratings - PRIMARY evaluation), (2) OneStopEnglish (567 examples, 3 reading levels - categorical),
  (3) Wikilarge (494 examples with complexity pairs), (4) agentlans/readability (13,095 examples with grade-level scores).
  For each dataset: (a) Compute compression ratios using gzip, LZMA, bz2, (b) Compute 5 traditional readability formulas (FRE,
  FKGL, SMOG, ARI, CLI) via textstat, (c) Calculate Pearson and Spearman correlations with human judgments or grade levels,
  (d) Compute bootstrap confidence intervals (1000 iterations) for all correlation estimates, (e) Run regression analysis:
  compression-only vs. compression+traditional metrics to test if they capture complementary signals, (f) Compute Variance
  Inflation Factors (VIF) to check collinearity between predictors. Primary metric: correlation on CommonLit test set (has
  actual human ratings). Secondary: performance on other datasets. Output: correlation tables with CIs, regression results,
  collinearity analysis, and honest assessment of whether hypotheses are supported.
depends_on:
- id: art_QwBDxq5baS6t
  label: dataset
  relation_type:
  relation_rationale:
</artifact_direction>

<dependencies>
Completed artifacts this artifact can use during execution.

--- Dependency 1 ---
id: art_QwBDxq5baS6t
type: dataset
title: Readability Benchmark Datasets
summary: >-
  Successfully collected and standardized 4 readability benchmark datasets containing 14,629 total examples. Datasets include:
  (1) agentlans/readability (13,095 examples with grade-level scores derived from FineWeb-Edu and TinyStories), (2) CommonLit
  test set (473 examples with human readability ratings from Kaggle competition), (3) OneStopEnglish (567 examples at 3 reading
  levels - elementary/intermediate/advanced, established benchmark from Vajjala & Lučić 2018), (4) Wikilarge (494 examples
  with paired complex/simple texts). All datasets are in English and contain text excerpts with readability scores suitable
  for compression-based readability scoring validation. Output files are standardized to exp_sel_data_out.json schema with
  input (text), output (readability score), and metadata fields. Schema validation passed. Generated full (18MB), mini (20KB),
  and preview (4KB) versions. Datasets are ready for use in experiment pipeline to validate novel compression-based readability
  scoring method.
workspace_path: >-
  /ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_dataset_1
out_expected_files:
- data.py
- full_data_out.json
- preview_data_out.json
- mini_data_out.json
out_dependency_files:
  file_list:
  - data.py
  - full_data_out.json
  - mini_data_out.json
  - preview_data_out.json
  data_file_paths:
  - full_data_out.json
  - mini_data_out.json
  - preview_data_out.json
</dependencies>

<instructions>
YOUR ROLE: Write a detailed PLAN for the artifact. A separate executor agent runs the actual artifact later.

You are a PLANNER, not an executor. Your output is a plan that tells the executor what to do and how.
Do NOT execute the artifact itself — a separate agent handles that. Your job is to plan it so well that the executor can follow your plan step by step.

You CAN and SHOULD: search the web, read papers, and explore library docs to make your plan concrete.
You CANNOT run shell commands or scripts — code execution is disabled. Research via web tools only.

Do NOT do the executor's job: don't download datasets, don't implement code, don't run experiments, don't write proofs, don't compute evaluations.

<artifact_executor_scope>
IMPORTANT: Each artifact executor has a focused prompt that guides it to do ONE thing well. It will NOT perform tasks outside its scope — assigning the wrong work to the wrong artifact type wastes an iteration. Match the task to the right executor.

EXPERIMENT executor scope:
  Output: method_out.json with results (metrics, predictions, analysis) — the core computational work
  DOES: Implement and run methods/algorithms, compute metrics, compare approaches, produce quantitative results
  DOES NOT: Collect new datasets (depends on DATASET artifacts for input data), write formal proofs
  This is the right artifact for any code that processes data and produces results
</artifact_executor_scope>

<artifact_planning_rules>
EXPERIMENT: Must depend on at least one DATASET. Define clear metrics and baselines before running. Consider trying multiple method variations rather than a single approach.
</artifact_planning_rules>


GOOD PLANS: specific, actionable, consider failure scenarios, build on the suggested approach.
BAD PLANS: vague hand-waving, ignoring the suggested approach, missing critical executor details.
</instructions><user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>

---

Output the result as JSON to: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_2/gen_plan/gen_plan_experiment_1/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "description": "Plan for an EXPERIMENT artifact.",
  "properties": {
    "title": {
      "description": "Plan title in plain, everyday language \u2014 short and jargon-free so a non-expert grasps it at a glance and it fits the run visualizations. Aim for about 4-8 words (~40 characters).",
      "title": "Title",
      "type": "string"
    },
    "summary": {
      "default": "",
      "description": "Brief summary",
      "title": "Summary",
      "type": "string"
    },
    "runpod_compute_profile": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "default": "cpu_light",
      "description": "Compute tier for execution \u2014 pick from the available profiles list (e.g., 'gpu', 'cpu_heavy', 'cpu_light'). Only used in RunPod mode.",
      "title": "Runpod Compute Profile"
    },
    "implementation_pseudocode": {
      "description": "High-level pseudocode for the experiment implementation",
      "title": "Implementation Pseudocode",
      "type": "string"
    },
    "fallback_plan": {
      "description": "What to do if the primary approach fails - alternative methods, simplified versions",
      "title": "Fallback Plan",
      "type": "string"
    },
    "testing_plan": {
      "description": "How to validate the experiment works: start with small/fast tests, look for confirmation signals before running full-scale experiments",
      "title": "Testing Plan",
      "type": "string"
    }
  },
  "required": [
    "title",
    "implementation_pseudocode",
    "fallback_plan",
    "testing_plan"
  ],
  "title": "ExperimentPlan",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_2/gen_plan/gen_plan_experiment_1/.sdk_openhands_agent_struct_out.json`.
````

### [2] HUMAN-USER prompt · 2026-07-09 02:17:44 UTC

```
Propose a simple, novel ML method for scoring text readability and validate it.
```

### [3] SKILL-INPUT — aii-web-tools · 2026-07-09 02:17:58 UTC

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

### [4] SYSTEM-USER prompt · 2026-07-09 02:18:25 UTC

```
<validation-feedback>
Attempt 1 failed validation.

You have not created the output file `.sdk_openhands_agent_struct_out.json` yet. Use the Write tool to create it.

Please use the Write tool to overwrite `.sdk_openhands_agent_struct_out.json` with corrected JSON. Do not invent new fields; match the schema you were given.
</validation-feedback>
```

### [5] SKILL-INPUT — aii-json · 2026-07-09 02:21:22 UTC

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
