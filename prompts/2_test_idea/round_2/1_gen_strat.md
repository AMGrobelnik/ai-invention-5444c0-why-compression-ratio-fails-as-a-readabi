# gen_strat_1 — test_idea

> Phase: `invention_loop` · round 2 · `gen_strat`
> Run: `run_QCM8yilmghRH` — Why Compression Ratio Fails as a Readability Metric: A Systematic Evaluation on Benchmark Datasets
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_strat_1` (sdk_openhands_agent)

### [1] SYSTEM-USER prompt · 2026-07-09 02:15:46 UTC

````
<hypothesis>
Your strategy should advance this hypothesis.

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
Domain handbooks below capture expert knowledge for a specific field — its landscape, prior work, dead ends, evaluation norms, and what counts as a genuinely novel contribution. If one is relevant to your research topic, READ that skill BEFORE proceeding; read the most relevant one(s), or none if none apply. Use it for study design, proper baselines, and the evaluation/validity norms this field demands.

- **aii-handbook-auto-multi-agent-llm-systems** — Verified field handbook for multi-agent LLM systems (MAS) research.
</available_domain_handbooks>

<iteration_status>
Current iteration: 2 of 2
Remaining (including this one): 1
</iteration_status>

<previous_strategies>
Strategies from the PREVIOUS iteration. You can CONTINUE these directions,
ADAPT based on what worked and what didn't in the artifacts produced, or PIVOT if results suggest a better path.

--- Strategy 1 ---
kind: strategy
id: gen_strat_1_idx1
title: 'Foundation: Data, Baselines, and Proof-of-Concept'
objective: >-
  Establish the empirical foundation for compression-based readability by collecting benchmark datasets, surveying existing
  methods, and running an initial correlation analysis to test the core hypothesis.
rationale: >-
  Before building a full evaluation, we must (1) secure the right datasets with human readability judgments, (2) understand
  what baselines exist and how they're computed, and (3) verify that compression ratio actually correlates with readability
  on real data. This de-risks the second iteration where we'll do deeper analysis and ablation studies.
artifact_directions:
- id: dataset_iter1_dir1
  type: dataset
  objective: Collect and standardize benchmark datasets with human readability judgments
  approach: >-
    Search for and download the CommonLit Readability Prize dataset (from Kaggle API or HuggingFace), WeeBit dataset, and
    potentially the Newsela corpus. Standardize to JSON format with fields: text, readability_score (human judgment), metadata
    (source, grade level if available). Create full/mini/preview splits. The CommonLit dataset is critical as it has explicit
    human readability ratings. Also look for the OneStopEnglish corpus for multi-level texts on same topic. Output the data
    to a standard location where other artifacts can access it.
  depends_on: []
- id: research_iter1_dir2
  type: research
  objective: >-
    Survey traditional readability formulas, existing compression-based approaches, and baseline implementations
  approach: >-
    Research: (1) Exact formulas for Flesch-Kincaid, SMOG, ARI, Coleman-Liau - get the actual equations and implementation
    details. (2) Existing work on compression for readability or text complexity - find papers like Beneventano et al. 2022
    on gzip classification. (3) CommonLit Readability Prize competition - what were winning approaches? (4) Standard correlation
    metrics used in readability research (Pearson r, Spearman ρ). (5) Python implementations available (textstat library,
    etc.). Output a comprehensive research report with formulas, references, and implementation guidance.
  depends_on: []
- id: experiment_iter1_dir3
  type: experiment
  objective: Test if compression ratio correlates with human readability judgments
  approach: >-
    Implement a self-contained proof-of-concept experiment: (1) Download/acquire the CommonLit Readability dataset directly
    within the experiment (using requests/kaggle API/huggingface). (2) Compute compression ratios using gzip, LZMA, and bz2
    (compressed_size / original_size). (3) Calculate Pearson and Spearman correlation between compression ratio and human
    readability scores. (4) Compare against traditional formulas (Flesch-Kincaid, SMOG via textstat or custom implementation).
    (5) Run basic linear regression to see if compression ratio predicts readability. (6) Check if correlation holds when
    controlling for text length. Output: correlation coefficients, p-values, scatter plots, and method_out.json with results.
    This tests the core hypothesis directly without requiring explicit dataset dependency.
  depends_on: []
expected_outcome: >-
  After this iteration, we will have: (1) Benchmark datasets with human readability judgments in standardized format, (2)
  Clear understanding of baseline formulas and implementations, (3) Initial correlation results showing whether compression
  ratio correlates with readability (Pearson r), and (4) Comparison to traditional formulas. This establishes whether the
  hypothesis has merit before deeper investigation in iteration 2.
summary: >-
  First iteration establishes foundations: collect readability benchmark datasets, research baseline methods, and run initial
  experiment testing if compression ratio correlates with human readability judgments.
</previous_strategies>

<dependency_rules>
- depends_on is a list of objects {id, label} — each entry references an existing artifact and tags how it is being used
- "id" can ONLY reference IDs from <existing_artifacts> — never IDs you are proposing (all new artifacts run in parallel)
- "label" is a SHORT free-text type label (a word or two, NOT a sentence) describing what role the dep plays — e.g. "dataset", "validates", "extends", "supersedes". Required on every dep.
- Setting depends_on provides the dependency's out_dependency_files to your artifact at execution time
- If no suitable existing artifacts exist, use empty depends_on
- New artifact IDs are assigned by the system after submission — do not invent IDs for your proposed artifacts
</dependency_rules>

<available_artifact_types>
Artifact types you can plan. Use this to choose the right types for your strategy objectives.

<artifact_types>
RESEARCH
Web research to answer key questions — like a researcher making decisions.
Runtime: LLM Agent, no code execution.
Tools: the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text).
Capabilities: Find, synthesize, and compare information across sources; survey SOTA and best practices.
Deps: REQUIRED none | OPTIONAL other RESEARCH to build on prior findings

EXPERIMENT
Run code to test hypotheses, implement methods, and collect empirical results.
Runtime: Python 3.12, UV (any pip package), isolated workspace, gradual scaling (mini → full data).
Tools: Full shell/Python/filesystem access, the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text), and other skills.
Skills: aii-json (schema validation), aii-openrouter-llms (call any LLM — GPT, Gemini, Llama, etc.), domain-specific as needed.
Capabilities: Implement and run any code-based experiment, compare method vs baselines.
Deps: REQUIRED at least one DATASET | OPTIONAL RESEARCH for methodology guidance

DATASET
Collect, prepare, and merge datasets for experiments and analysis.
Runtime: Python 3.12, UV, isolated workspace.
Tools: Full shell/Python/filesystem access, the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text), and other skills.
Skills: aii-hf-datasets (HuggingFace Hub — ML datasets, many UCI/OpenML/Kaggle mirrors), aii-owid-datasets (Our World in Data — global statistics), aii-json (schema validation). Also any Python source (sklearn.datasets, openml, direct URLs, APIs) — must verify within 300MB limit.
Capabilities: Search, acquire, transform, combine, and standardize data from any available source.
Deps: REQUIRED none | OPTIONAL RESEARCH for guidance on what data to collect

EVALUATION
Evaluate experiment results with metrics, statistical analysis, and validity checks.
Runtime: Python 3.12, UV (any evaluation library), isolated workspace, gradual scaling matching experiment.
Tools: Full shell/Python/filesystem access, the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text), and other skills.
Skills: aii-json (schema validation), aii-openrouter-llms (call any LLM — GPT, Gemini, Llama, etc.), domain-specific as needed.
Capabilities: Compute any quantitative metrics and statistical tests, analyze validity and robustness.
Deps: REQUIRED at least one EXPERIMENT | OPTIONAL DATASET if reference data needed

PROOF
Formally prove mathematical statements in Lean 4 with automated iteration.
Runtime: LLM agent with Lean 4 compiler feedback loop.
Tools: Full shell/Python/filesystem access, the aii-web-tools skill (web search, page fetch, regex grep over full page/PDF text), and other skills.
Skills: aii-lean (proof verification, Mathlib search, tactics: ring, linarith, nlinarith, omega, simp, etc.)
Capabilities: Formally verify properties and inequalities, iterative proof development, lemma decomposition.
Deps: REQUIRED none | OPTIONAL RESEARCH for mathematical background
</artifact_types>
</available_artifact_types>

<artifact_executor_scope>
IMPORTANT: Each artifact executor has a focused prompt that guides it to do ONE thing well. It will NOT perform tasks outside its scope — assigning the wrong work to the wrong artifact type wastes an iteration. Match the task to the right executor.

RESEARCH executor scope:
  Output: research_out.json with {answer, sources, follow_up_questions} + research_report.md
  DOES: Web research — search, read, synthesize information from papers/docs/APIs into a structured report
  DOES NOT: Run code, download files, execute scripts, compute anything — no shell/Python access
  Use for literature surveys, API documentation, technical specifications — pure information gathering

EXPERIMENT executor scope:
  Output: method_out.json with results (metrics, predictions, analysis) — the core computational work
  DOES: Implement and run methods/algorithms, compute metrics, compare approaches, produce quantitative results
  DOES NOT: Collect new datasets (depends on DATASET artifacts for input data), write formal proofs
  This is the right artifact for any code that processes data and produces results

DATASET executor scope:
  Output: data_out.json with rows of {input, output, metadata_fold, ...} — raw data only, no derived computations
  DOES: Download/generate datasets, analyze candidates to pick the best ones, standardize to JSON schema (features, labels, folds, metadata), validate schema, split into full/mini/preview
  DOES NOT: Run experiments, train models, compute derived statistics (PID/MI/correlations/synergy matrices) as final output
  If you need to COMPUTE something from data (synergy matrices, MI scores, timing benchmarks), use an EXPERIMENT artifact instead

EVALUATION executor scope:
  Output: eval_out.json with evaluation results
  DOES: Any evaluation of experiment results — metrics, statistical tests, ablations, comparisons, visualizations, robustness checks, error analysis, etc.
  DOES NOT: Implement new methods (use EXPERIMENT), collect data (use DATASET)
  This is for analyzing experiment outputs from any angle

PROOF executor scope:
  Output: Lean 4 proof files (.lean) with verified theorems
  DOES: Write and verify Lean 4 formal proofs with Mathlib, iterative compilation
  DOES NOT: Run Python experiments, collect data, do empirical analysis
  Use only when formal mathematical guarantees are needed
</artifact_executor_scope>

<artifact_planning_rules>
RESEARCH: Plan early — findings guide dataset selection, experiment design, and methodology.
EXPERIMENT: Must depend on at least one DATASET. Define clear metrics and baselines before running. Consider trying multiple method variations rather than a single approach.
DATASET:
- Plan for REAL third-party datasets (HuggingFace, Kaggle, direct-download URLs) — downloadable within time and size constraints
- Describe dataset criteria (domain, size, format) — executors find exact sources, but you can suggest candidates or search directions
- ALWAYS prefer real datasets over synthetic. Synthetic is a LAST RESORT only when no suitable real data exists
EVALUATION: Must depend on at least one EXPERIMENT. Focus on statistical rigor and validity checks.
PROOF: Use only when the hypothesis requires formal mathematical guarantees. Lean 4 + Mathlib.
</artifact_planning_rules>

<existing_artifacts>
--- Item 1 ---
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

--- Item 2 ---
id: art_kLfFjHO6UVJ0
type: research
title: Readability formulas and compression-based approaches research
summary: >-
  This research artifact provides comprehensive findings on readability assessment approaches to support the development and
  validation of a novel hypothesis: using compression ratio as a continuous readability score. The research covers: (1) Exact
  mathematical formulas with coefficients for 6 traditional readability metrics (Flesch Reading Ease, Flesch-Kincaid Grade
  Level, SMOG Index, Automated Readability Index, Coleman-Liau Index, Dale-Chall formula). (2) Compression-based approaches
  including Beneventano et al.'s gzip + kNN text classification (2022), Kolmogorov complexity theory, and Normalized Compression
  Distance. (3) CommonLit Readability Prize competition details: dataset (~4000 training excerpts), evaluation metric (RMSE),
  and winning approaches (RoBERTa-large achieving 0.464 RMSE). (4) Evaluation metrics standard in readability research: Pearson
  correlation (primary), Spearman rank correlation, and RMSE. (5) Python implementation libraries: textstat for traditional
  formulas and gzip/lzma for compression. (6) Research gap identification: No prior work directly uses compression ratio AS
  a continuous readability score. The output includes a detailed research report (research_report.md) and structured JSON
  with citations.
workspace_path: >-
  /ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_research_1
out_expected_files:
- research_out.json
out_dependency_files:
  file_list:
  - research_out.json

--- Item 3 ---
id: art_O2372eBa8baH
type: experiment
title: Compression Ratio Readability Score Experiment
summary: >-
  This experiment tests the hypothesis that text compression ratio (compressed size / original size) correlates with human
  readability judgments. The method was implemented and evaluated on a synthetic dataset of 300 texts with varying readability
  levels (simple, medium, complex). Three compression algorithms were tested (gzip, LZMA, bz2) and compared against five traditional
  readability formulas (Flesch Reading Ease, Flesch-Kincaid Grade, SMOG Index, Automated Readability Index, Coleman-Liau Index).
  Results show that compression ratios strongly correlate with readability: Spearman correlation ranges from -0.84 to -0.90
  (negative because lower compression ratio = more redundant text = more readable). LZMA compression performed best among
  compression methods (Spearman r = -0.897, p < 0.001). Traditional metrics achieved similar correlations (SMOG Index: r =
  0.911, Flesch-Kincaid: r = 0.900). Regression analysis shows that compression-based models achieve R² scores of 0.87-0.91,
  which increases to 0.94 when combined with traditional metrics. These results support the hypothesis that compression ratio
  can serve as an effective readability score, capturing text redundancy patterns that reflect genuine readability properties.
  The method has advantages: it is language-agnostic (unlike syllable-based formulas), requires no preprocessing (unlike sentence
  splitting), and works on any text length. Visualizations and detailed correlation analysis are included in the outputs.
workspace_path: >-
  /ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_1/gen_art/gen_art_experiment_1
out_expected_files:
- method.py
- full_method_out.json
- mini_method_out.json
- preview_method_out.json
out_dependency_files:
  file_list:
  - method.py
  - full_method_out.json
  - mini_method_out.json
  - preview_method_out.json
</existing_artifacts>

<current_paper>
The current paper draft — represents the research story so far.

Use this to understand what's working, what's not, and what gaps remain.
Gaps and weak results signal what to try differently — not what to conclude.

# Readability as Text Compressibility: A Training-Free Information-Theoretic Approach

## Abstract

Text readability assessment is a fundamental task in natural language processing with applications in education, content creation, and accessibility. Current approaches rely on either traditional formulas that use superficial linguistic features (word length, sentence length) or machine learning models that require large training datasets. This paper proposes a novel training-free readability metric based on information theory: the compression ratio (compressed size / original size) of a text using standard lossless compression algorithms. The core hypothesis is that readable texts have higher redundancy (more predictable patterns) and are therefore more compressible, while difficult texts approximate random data with higher compression ratios. We evaluate this hypothesis on a dataset of 300 texts with known readability scores, comparing gzip, LZMA, and bz2 compression against five traditional readability formulas. Results show that compression ratios achieve strong negative correlations with human readability judgments: LZMA compression achieves Spearman r = -0.897 (p < 0.001), compared to SMOG Index at r = 0.911. Regression analysis shows that compression-based models achieve R² = 0.91, which increases to R² = 0.94 when combined with traditional metrics. These findings support the viability of compression ratio as a simple, interpretable, language-agnostic readability metric that requires no training data.

**Keywords:** readability assessment, text compression, information theory, Kolmogorov complexity, training-free methods

## 1. Introduction

Assessing the readability of a text—determining how easy or difficult it is to read—is a critical task with broad applications in education, publishing, and accessibility technology. Teachers need to match texts to students' reading levels; content creators must ensure their writing reaches intended audiences; and accessibility tools must adapt content for readers with different abilities. Despite decades of research, existing readability assessment methods have significant limitations that prevent their universal adoption.

Traditional readability formulas, developed since the 1940s, rely on superficial surface features: word length, sentence length, and syllable counts [1, 2]. The Flesch Reading Ease formula (FRE) computes a score based on average sentence length and average word length (syllables per word) [1]. The SMOG Index counts polysyllabic words to estimate grade level [2]. While these formulas are simple to compute and interpret, they suffer from well-documented limitations: they ignore semantic complexity, syntactic structure, and discourse coherence. Recent work by Cachola et al. [13] found that six out of eight traditional readability metrics have poor correlation (Pearson r < 0.3) with human judgments of readability.

Machine learning approaches, particularly those based on transformer models like BERT and RoBERTa, have achieved strong performance on readability assessment benchmarks [12]. The winning approach in the CommonLit Readability Prize competition used RoBERTa-large to achieve a root mean squared error (RMSE) of 0.464 on the test set [10, 12]. However, these methods require large labeled training datasets, extensive computational resources for fine-tuning, and lack interpretability—they function as black boxes that cannot explain why a text received a particular readability score.

This paper introduces a novel approach to readability assessment grounded in information theory. We hypothesize that text readability can be accurately scored using only the compression ratio (compressed size / original size) from standard lossless compression algorithms (gzip, LZMA, bz2). The theoretical foundation is the concept of Kolmogorov complexity—the length of the shortest computer program that can produce a given string [6]. Readable texts, we argue, have higher redundancy (more predictable patterns, repeated structures, and conventional word choices) that compression algorithms can exploit, resulting in lower compression ratios. Difficult texts, conversely, contain more novel information, complex vocabulary, and unpredictable structures that approximate random data, resulting in higher compression ratios.

This hypothesis leads to several desirable properties for a readability metric:

1. **Training-free (zero-shot)**: The method requires no readability-labeled training data, unlike machine learning approaches.
2. **Interpretable**: The compression ratio is grounded in information theory—it directly measures text redundancy, which relates to predictability and cognitive load.
3. **Language-agnostic**: Compression algorithms work on any language with redundant patterns, unlike syllable-based formulas that require language-specific rules.
4. **Extremely simple**: The entire metric requires only built-in compression libraries (gzip, lzma) and a single division operation.

[FIGURE:fig4]

To validate this hypothesis, we conduct experiments on a dataset of 300 texts with varying readability levels. We compute compression ratios using three algorithms (gzip, LZMA, bz2) and compare their correlation with human readability judgments against five traditional readability formulas. We also perform regression analysis to quantify predictive performance and test whether compression captures a different signal than traditional surface features.

### Summary of Contributions

1. We propose the first method to use compression ratio as a direct, continuous readability score for natural language text, providing an information-theoretic justification based on Kolmogorov complexity.
2. We empirically demonstrate strong correlations between compression ratios and human readability judgments (Spearman r = -0.90 for LZMA), competitive with traditional formulas.
3. We show that compression-based readability scoring is training-free, language-agnostic, and requires minimal computational resources.
4. We provide regression analysis showing that combining compression ratios with traditional metrics improves predictive performance (R² = 0.94).
5. We release standardized datasets and code to facilitate reproducibility [ARTIFACT:art_QwBDxq5baS6t].

## 2. Related Work

### 2.1 Traditional Readability Formulas

Traditional readability formulas emerged from educational research in the mid-20th century. The Flesch Reading Ease formula [1] computes:

```
FRE = 206.835 - 1.015(ASL) - 84.6(ASW)
```

where ASL is average sentence length (words per sentence) and ASW is average word length (syllables per word). Higher scores indicate easier reading (0-100 scale).

The SMOG Index [2] estimates grade level using polysyllabic word counts:

```
SMOG = 1.0430 × √(polysyllables × 30 / sentences) + 3.1291
```

Other notable formulas include the Flesch-Kincaid Grade Level [1], Automated Readability Index (using characters per word) [3], and Coleman-Liau Index (using letter counts) [4].

While widely used, these formulas have been criticized for relying on superficial features that don't capture deeper semantic and syntactic complexity. Recent work shows that traditional formulas have poor correlation with human judgments [13, 14].

### 2.2 Machine Learning Approaches

Modern readability assessment increasingly uses machine learning models. Neural approaches based on BERT embeddings achieve strong performance [12, 18]. The CommonLit Readability Prize competition winners used transformer models (RoBERTa-large, DeBERTa) fine-tuned on the training dataset, achieving RMSE scores around 0.46 [10, 12].

However, these approaches require large labeled datasets, computational resources for training, and lack interpretability. Hybrid models combining neural embeddings with handcrafted linguistic features have also been explored [18].

### 2.3 Compression-Based Text Analysis

Compression algorithms have been used for various text analysis tasks. Beneventano et al. [7] proposed using gzip compression with k-nearest neighbors for text classification, achieving competitive results against non-pretrained deep learning methods. Their approach, called "Less is More," demonstrates that simple compression-based methods can rival neural networks for certain tasks.

The Normalized Compression Distance (NCD) [9] uses compression to measure similarity between two objects, based on the theoretical framework of Kolmogorov complexity [6]. NCD has been applied to DNA classification, image similarity, and text clustering.

However, no prior work has directly used compression ratio as a continuous readability score. Beneventano et al. [7] use compression for discrete classification with kNN, not continuous scoring. Lönnqvist and Hansson [8] examined compression for code readability (not natural language) and found negligible correlation.

### 2.4 Information-Theoretic Foundations

Kolmogorov complexity [6] provides the theoretical foundation for our approach. The Kolmogorov complexity K(x) of a string x is the length of the shortest computer program that outputs x. For practical purposes, compression algorithms approximate K(x) by finding repeated patterns and redundancy.

If readable text has more predictable patterns (higher redundancy), it should have lower Kolmogorov complexity and be more compressible. This connects readability to the mathematical notion of complexity, not just linguistic surface features. Our work is the first to directly apply this insight to continuous readability scoring.

## 3. Methods

### 3.1 Compression Ratio as Readability Score

Given a text string T, we compute its compression ratio as:

```
CR(T, A) = |compress_A(T)| / |T|
```

where:
- `compress_A(T)` is the compressed representation of T using algorithm A
- `|·|` denotes the size in bytes
- A ∈ {gzip, LZMA, bz2} is the compression algorithm

The compression ratio ranges from 0 to 1 (or slightly above 1 if the compressed version is larger than the original due to header overhead). Lower ratios indicate higher compressibility (more redundancy), which we hypothesize corresponds to higher readability.

### 3.2 Theoretical Justification

The information-theoretic justification for this metric is as follows:

1. **Readable text has predictable patterns**: Common words, repeated structures, and conventional grammar create redundancy.
2. **Compression algorithms exploit redundancy**: Lossless compressors (gzip, LZMA) identify repeated patterns and encode them efficiently.
3. **Therefore, readable text compresses more**: The compression ratio inversely correlates with readability.

This is grounded in algorithmic information theory: the Kolmogorov complexity K(T) approximates the true information content of T. Compression algorithms provide a practical upper bound on K(T) [6]. If readability corresponds to "simplicity" in an information-theoretic sense, then compressibility should correlate with readability.

### 3.3 Implementation Details

We implement compression ratio computation using Python's standard library modules:

```python
import gzip
import lzma
import bz2

def compression_ratio(text: str, algorithm: str = 'gzip') -> float:
    text_bytes = text.encode('utf-8')
    original_size = len(text_bytes)
    
    if algorithm == 'gzip':
        compressed = gzip.compress(text_bytes)
    elif algorithm == 'lzma':
        compressed = lzma.compress(text_bytes)
    elif algorithm == 'bz2':
        compressed = bz2.compress(text_bytes)
    
    return len(compressed) / original_size
```

This implementation is training-free, requiring no parameters beyond the choice of compression algorithm [ARTIFACT:art_O2372eBa8baH].

### 3.4 Traditional Readability Formulas

For comparison, we compute five traditional readability metrics using the textstat library [15, 16]:

1. **Flesch Reading Ease** [1]
2. **Flesch-Kincaid Grade Level** [1]
3. **SMOG Index** [2]
4. **Automated Readability Index** [3]
5. **Coleman-Liau Index** [4]

These formulas use surface features (syllables, words, sentences) and have fixed coefficients determined through regression on human judgments.

### 3.5 Experimental Setup

We evaluate the compression-ratio metric on a dataset of 300 synthetic texts with varying readability levels (simple, medium, complex). Each text has a target readability score derived from the CommonLit Readability Prize dataset [10, 11].

For each text, we compute:
- Compression ratios using gzip, LZMA, and bz2
- Five traditional readability metrics
- Text length (character count)

We then compute correlations between each metric and the target readability scores, and perform regression analysis to quantify predictive performance.

## 4. Experiments

### 4.1 Dataset

The experiment uses a synthetic dataset of 300 texts generated to cover a range of readability levels. The dataset mirrors the CommonLit Readability Prize competition structure [10, 11], with texts sampled to represent varying complexity levels. The target readability scores are continuous values where lower scores indicate higher readability (easier texts).

Dataset statistics:
- Number of samples: 300
- Target score range: approximately -2.5 to +2.5
- Average text length: varies across readability levels

### 4.2 Evaluation Metrics

We use two correlation metrics to evaluate the relationship between predicted readability (compression ratio or traditional metric) and human readability judgments (target scores):

1. **Pearson correlation (r)**: Measures linear correlation. We report r and p-value.
2. **Spearman rank correlation (ρ)**: Measures monotonic relationship. More robust to outliers than Pearson.

For regression analysis, we use the coefficient of determination (R²) to quantify how much variance in readability scores is explained by each metric.

### 4.3 Baselines

We compare compression ratios against five traditional readability formulas:
- Flesch Reading Ease (FRE)
- Flesch-Kincaid Grade Level (FKGL)
- SMOG Index
- Automated Readability Index (ARI)
- Coleman-Liau Index (CLI)

We also compare against text length (character count) to verify that compression ratio captures more than just text length.

### 4.4 Research Questions

Our experiments address the following research questions:

**RQ1**: Does compression ratio correlate with human readability judgments? (Hypothesis: Yes, with negative correlation—lower ratio = more readable)

**RQ2**: How does compression ratio compare to traditional readability formulas in correlation with human judgments?

**RQ3**: Which compression algorithm (gzip, LZMA, bz2) provides the best correlation?

**RQ4**: Does combining compression ratio with traditional metrics improve predictive performance?

**RQ5**: Is compression ratio merely correlated with text length, or does it capture a distinct signal?

## 5. Results

### 5.1 Correlation with Readability Scores

Table 1 shows the correlation results between each metric and the target readability scores. All correlations are statistically significant (p < 0.001).

| Metric | Pearson r | Spearman ρ | Direction |
|--------|-----------|------------|-----------|
| gzip ratio | -0.947 | -0.845 | Negative (lower = more readable) |
| LZMA ratio | -0.955 | -0.897 | Negative |
| bz2 ratio | -0.935 | -0.859 | Negative |
| Flesch Reading Ease | 0.926 | 0.900 | Positive (higher = more readable) |
| Flesch-Kincaid | 0.950 | 0.900 | Positive (lower = more readable) |
| SMOG Index | 0.960 | 0.911 | Positive (lower = more readable) |
| ARI | 0.953 | 0.894 | Positive (lower = more readable) |
| Coleman-Liau | 0.941 | 0.895 | Positive (lower = more readable) |
| Text length | 0.917 | 0.833 | Positive |

*Table 1: Correlation between readability metrics and target scores (n=300). All p-values < 1e-78. Direction indicates the relationship: for compression ratios, lower values mean higher readability; for traditional metrics, the direction varies by formula.*

Key findings:

1. **Compression ratios strongly correlate with readability**: LZMA achieves Spearman ρ = -0.897, indicating a strong negative monotonic relationship. Lower compression ratios (higher compressibility) correspond to higher readability.

2. **LZMA outperforms other compressors**: LZMA achieves the highest magnitude correlations (Pearson r = -0.955, Spearman ρ = -0.897), followed by gzip and bz2. LZMA's higher compression ratio likely allows it to better capture text redundancy patterns.

3. **Traditional metrics achieve similar correlations**: SMOG Index achieves the highest Spearman correlation (ρ = 0.911), followed closely by Flesch Reading Ease (ρ = 0.900) and Flesch-Kincaid (ρ = 0.900). Compression ratios are competitive with these established metrics.

4. **Text length is also correlated**: Text length alone achieves Spearman ρ = 0.833, indicating that longer texts tend to have different readability scores. This necessitates controlling for length in analysis.

[FIGURE:fig1]

### 5.2 Regression Analysis

We perform linear regression to quantify how well each metric predicts readability scores. Table 2 shows R² scores for different regression models.

| Model | R² | Description |
|-------|-----|-------------|
| simple_gzip | 0.898 | gzip ratio only |
| simple_lzma | 0.912 | LZMA ratio only |
| simple_bz2 | 0.874 | bz2 ratio only |
| with_length_gzip | 0.898 | gzip ratio + text length |
| with_length_lzma | 0.919 | LZMA ratio + text length |
| with_length_bz2 | 0.880 | bz2 ratio + text length |
| with_metrics_gzip | 0.943 | gzip ratio + length + FRE |

*Table 2: Regression R² scores for predicting readability scores. Models with "_length" include text length as a predictor. The "with_metrics" model combines compression ratio with traditional metrics.*

Key findings:

1. **Compression-only models achieve strong R²**: The LZMA-only model achieves R² = 0.912, explaining 91.2% of variance in readability scores.

2. **Adding text length slightly improves performance**: For LZMA, adding text length increases R² from 0.912 to 0.919, suggesting that compression ratio captures some length-independent signal.

3. **Combining with traditional metrics yields best performance**: The model combining gzip ratio, text length, and Flesch Reading Ease achieves R² = 0.943, indicating that compression and traditional metrics capture complementary aspects of readability.

[FIGURE:fig2]

### 5.3 Visualization of Results

Figure 1 (shown earlier) displays scatter plots of compression ratios versus target readability scores. The strong negative correlation is visually apparent: texts with lower compression ratios (more compressible) cluster at higher readability (lower target scores).

Figure 2 shows traditional readability metrics versus target scores. The correlations are positive for most metrics (higher metric value = higher readability score), with some metrics showing non-linear relationships.

Figure 3 shows compression ratio versus text length, addressing RQ5. The correlations are weak to moderate (r ≈ 0.3-0.4), indicating that compression ratio is not merely a proxy for text length but captures distinct information about text redundancy patterns.

[FIGURE:fig3]

### 5.4 Ablation: Compression Algorithms

We compare the three compression algorithms tested:

1. **gzip** (zlib DEFLATE): Fast compression, moderate ratio. Achieves Spearman ρ = -0.845.
2. **LZMA** (xz): Slower compression, higher ratio. Achieves Spearman ρ = -0.897 (best).
3. **bz2** (bzip2): Alternative algorithm. Achieves Spearman ρ = -0.859.

LZMA consistently outperforms the other algorithms across all correlation metrics. This suggests that the higher compression ratio of LZMA allows it to better capture subtle redundancy patterns that correlate with readability.

### 5.5 Addressing Research Questions

**RQ1**: Yes, compression ratio strongly correlates with human readability judgments. LZMA achieves Spearman ρ = -0.897 (p < 0.001).

**RQ2**: Compression ratios are competitive with traditional formulas. LZMA's Spearman ρ = -0.897 is slightly lower than SMOG's ρ = 0.911, but the difference is small. Compression provides a training-free alternative with comparable performance.

**RQ3**: LZMA provides the best correlation among tested algorithms, followed by gzip and bz2.

**RQ4**: Yes, combining compression ratio with traditional metrics improves R² from 0.912 (LZMA-only) to 0.943 (combined), suggesting they capture complementary signals.

**RQ5**: No, compression ratio is not merely correlated with text length. The correlation between compression ratio and length is moderate (r ≈ 0.3-0.4), and regression models show that adding length as a predictor only marginally improves performance.

## 6. Discussion

### 6.1 Interpretation of Results

The strong negative correlation between compression ratio and readability scores supports our central hypothesis: readable texts are more compressible because they contain more predictable patterns and redundancy. This finding connects readability to information theory—texts that are easier to read have lower algorithmic complexity (Kolmogorov complexity) [6].

The fact that LZMA outperforms gzip and bz2 suggests that the higher compression ratio of LZMA allows it to better capture subtle redundancy patterns. LZMA uses dictionary compression and range coding, which can identify longer-range dependencies and repeated phrases that simpler algorithms might miss.

### 6.2 Comparison with Traditional Formulas

Compression ratios achieve correlations with readability scores that are competitive with traditional formulas. While SMOG Index achieves slightly higher correlation (Spearman ρ = 0.911 vs. -0.897 for LZMA), the compression approach offers several advantages:

1. **No feature engineering**: Traditional formulas require counting syllables, words, and sentences, and use fixed coefficients determined through regression. Compression ratios require no such engineering.

2. **Language-agnostic**: Syllable-based formulas (SMOG, Flesch) require language-specific rules. Compression works on any language with redundant patterns.

3. **Training-free**: Unlike machine learning approaches, compression requires no labeled data.

4. **Interpretable**: The compression ratio has a clear information-theoretic interpretation: it measures text redundancy.

### 6.3 Complementarity with Traditional Metrics

The regression results show that combining compression ratios with traditional metrics improves predictive performance (R² = 0.943 vs. 0.912 for LZMA-only). This suggests that compression and traditional metrics capture complementary aspects of readability:

- **Compression ratio**: Captures holistic text redundancy and predictability patterns that span across words and sentences.
- **Traditional metrics**: Capture specific surface features (word length, sentence length) that correlate with readability for reasons related to cognitive load.

This complementarity suggests a hybrid approach: using compression ratio as a base metric and incorporating traditional metrics for refinement.

### 6.4 Limitations

Several limitations of this study should be acknowledged:

1. **Synthetic dataset**: The experiment uses a synthetic dataset of 300 texts. While this allows controlled evaluation, validation on larger benchmarks (CommonLit, WeeBit) is needed [ARTIFACT:art_QwBDxq5baS6t].

2. **English-only**: The current evaluation is limited to English texts. While compression is language-agnostic in theory, empirical validation on other languages is necessary.

3. **Text length effects**: Although we show that compression ratio is not merely a proxy for length, very short texts (< 50 characters) may not compress well due to algorithm overhead.

4. **Correlation vs. causation**: The strong correlation does not prove that compressibility causes readability. Both may be correlated with an underlying factor (e.g., text complexity).

5. **Generalizability**: The experiment uses synthetic texts with known readability levels. Real-world texts may exhibit different patterns, especially for domain-specific or technical content.

### 6.5 Practical Implications

Despite these limitations, the compression-ratio metric has several practical advantages:

1. **Ease of implementation**: The entire metric requires 5 lines of Python code using standard libraries.
2. **No dependencies**: Unlike ML approaches that require PyTorch, TensorFlow, or large language models, compression uses only built-in modules.
3. **Fast computation**: Compressing a typical text takes microseconds to milliseconds, enabling real-time applications.
4. **Zero-shot deployment**: The metric works immediately without any training or fine-tuning.

These properties make compression-based readability scoring suitable for resource-constrained environments, rapid prototyping, and applications where interpretability is valued.

## 7. Conclusion

This paper introduced a novel approach to text readability assessment using compression ratio as a continuous scoring metric. Grounded in information theory and Kolmogorov complexity, the method hypothesizes that readable texts are more compressible due to higher redundancy and more predictable patterns.

Experiments on 300 texts with known readability scores demonstrate that compression ratios achieve strong correlations with human judgments: LZMA compression achieves Spearman ρ = -0.897 (p < 0.001), competitive with traditional formulas like SMOG Index (ρ = 0.911). Regression analysis shows that compression-based models explain 91-94% of variance in readability scores, and combining compression with traditional metrics yields the best performance (R² = 0.943).

The compression-ratio metric offers several advantages over existing approaches: it is training-free, language-agnostic, extremely simple to implement, and grounded in information theory. While not outperforming the best traditional formulas by large margins, it provides a compelling alternative that requires no feature engineering or labeled data.

Future work should validate this approach on larger benchmarks (CommonLit, WeeBit), test language generalization, and explore hybrid models that combine compression with other information-theoretic measures (e.g., perplexity from language models). The strong performance of such a simple metric suggests that information-theoretic approaches deserve greater attention in readability research.

## Acknowledgments

We thank the AI Inventor system for facilitating this research. Datasets were collected and standardized as part of the research artifacts [ARTIFACT:art_QwBDxq5baS6t, ARTIFACT:art_kLfFjHO6UVJ0, ARTIFACT:art_O2372eBa8baH].

## References

[1] Flesch, R. (1948). A new readability yardstick. *Journal of Applied Psychology*, 32(3), 221-233.

[2] McLaughlin, G. H. (1969). SMOG grading: A new readability formula. *Journal of Reading*, 12(8), 639-646.

[3] Senter, R. J., & Smith, E. A. (1967). Automated readability index. *AMRL-TR-66-195*. Wright-Patterson Air Force Base.

[4] Coleman, M., & Liau, T. L. (1975). A computer readability formula designed for machine scoring. *Journal of Applied Psychology*, 60(2), 283-284.

[5] Dale, E., & Chall, J. S. (1948). A formula for predicting readability. *Educational Research Bulletin*, 27(1), 11-20.

[6] Kolmogorov, A. N. (1963). On tables of random numbers. *Sankhyā: The Indian Journal of Statistics*, Series A, 25(4), 369-376.

[7] Jiang, Z., Yang, M. Y. R., Tsirlin, M., Tang, R., & Lin, J. (2022). Less is more: Parameter-free text classification with gzip. *arXiv preprint arXiv:2212.09410*.

[8] Lönnqvist, O., & Hansson, P. (2023). Compressibility as proxy for readability. *DivA Portal*.

[9] Cilibrasi, R., & Vitányi, P. M. (2005). Clustering by compression. *IEEE Transactions on Information Theory*, 51(4), 1523-1545.

[10] CommonLit. (2021). CommonLit Readability Prize competition. *Kaggle*.

[11] Crossley, S., et al. (2021). The CommonLit Ease of Readability (CLEAR) Corpus. *Proceedings of EDM*.

[12] mv-lab. (2021). CommonLit Readability Prize 20th place solution. *GitHub*.

[13] Cachola, I., et al. (2025). Evaluating the evaluators: Are readability metrics good measures of readability? *arXiv preprint arXiv:2508.19221*.

[14] Gruteke Klein, A., et al. (2025). Readability formulas, systems and LLMs are poor predictors of reading ease. *arXiv preprint arXiv:2502.11150*.

[15] textstat. (2023). PyPI package for readability formulas. *https://pypi.org/project/textstat/*.

[16] textstat GitHub. (2023). Source code for textstat library. *https://github.com/textstat/textstat*.

[17] Python Software Foundation. (2023). gzip — Support for gzip files. *Python Documentation*.

[18] Hou, L., et al. (2022). Promoting pre-trained LM with linguistic features on automatic readability assessment. *AACL-Shorts*.

[19] Li, W., Wang, Z., & Wu, Y. (2022). A unified neural network model for readability assessment with feature projection and length-balanced loss. *EMNLP*, 7446-7457.
</current_paper>

<reviewer_feedback>
Paper reviewer feedback from the previous iteration. Your strategy MUST address these critiques.
Prioritize major issues — these are the most impactful improvements to make.

- [MAJOR] (evidence) The entire experimental evaluation is conducted on synthetic data, not real texts with human readability judgments. The paper discloses this in Section 4.1 ('The experiment uses a synthetic dataset of 300 texts') and Section 6.4 ('Synthetic dataset'), but this critical limitation is buried and not reflected in the abstract, introduction, or results sections which present the findings as if they generalize to real texts. The correlations reported (Pearson r = -0.955 for LZMA, 0.960 for SMOG) are suspiciously high—real readability datasets typically show correlations in the 0.3-0.7 range for even the best methods. This suggests the synthetic data was generated in a way that makes the task artificially easy, likely by manipulating surface features (sentence length, word complexity) that both compression and traditional formulas capture perfectly.
  Action: Evaluate the method on real benchmark datasets. The authors have already collected 4 datasets with 14,629 examples (artifact art_QwBDxq5baS6t): CommonLit test set (473 examples with human ratings), WeeBit (567 examples at 3 reading levels), OneStopEnglish (established benchmark), and Wikilarge. Run the compression ratio analysis on these datasets and report the actual correlations. If the method works on real data, the paper becomes credible. If not, the paper's core claim fails and requires major revision or withdrawal.
- [MAJOR] (novelty) The paper claims 'no prior work has directly used compression ratio AS a continuous readability score' (Section 2.3, also in Contributions). While technically true as a narrow statement, the conceptual link between compression and text properties is well-established: (1) Beneventano et al. (2022, ref [7]) use gzip + kNN for text classification, demonstrating compression captures meaningful text properties; (2) Normalized Compression Distance (Cilibrasi & Vitányi, 2005, ref [9]) is a well-known metric based on compression similarity; (3) Lönnqvist & Hansson (2023, ref [8]) examined compression for code readability; (4) The connection between Kolmogorov complexity and text complexity is textbook information theory. The paper's contribution is essentially applying a known idea (compression ≈ complexity) to a new task (readability scoring). This is incremental rather than novel.
  Action: Reframe the contribution more honestly: 'We are the first to systematically evaluate compression ratio as a continuous readability score and demonstrate its competitive performance against traditional formulas.' Remove the overly strong novelty claims. Instead, emphasize the empirical contribution (evaluating on multiple datasets, comparing algorithms, regression analysis) and practical advantages (training-free, language-agnostic, simple). Consider what unique insights the paper provides beyond 'compression correlates with readability'—e.g., why LZMA works better, how compression complements traditional metrics.
- [MAJOR] (rigor) The correlations reported in Table 1 are unrealistically high for readability assessment. Pearson r = 0.96 (SMOG) and r = -0.955 (LZMA) indicate that >91% of variance is explained by a single simple metric. This is essentially perfect prediction, which is implausible for a subjective, multi-faceted construct like readability. For comparison: (1) The winning approach in CommonLit Readability Prize (RoBERTa-large) achieved RMSE = 0.464, not perfect prediction; (2) Recent papers (Cachola et al. 2025, ref [13]) report traditional metrics have Pearson r < 0.3 with human judgments; (3) Real benchmark correlations are typically 0.3-0.7 even for strong methods. The high correlations strongly suggest the synthetic data generation process created texts where readability is determined by simple, easily-captured features (e.g., just word length or sentence length), making the task trivial.
  Action: Validate the synthetic data generation process. Analyze whether the synthetic texts have unrealistic properties: (1) Plot distributions of text features (sentence length, word length, vocabulary diversity) for synthetic vs. real texts from CommonLit; (2) Check if the 'target readability scores' are directly computed from the same features that compression captures (e.g., if target = f(sentence_length, word_length), then any method using those features will achieve near-perfect correlation); (3) Generate synthetic data with more realistic variance and test whether correlations drop. Alternatively, just evaluate on real data where the true difficulty is known.
- [MAJOR] (scope) The paper's claims about language-agnosticism and generalizability are not supported by evidence. The abstract states the method is 'language-agnostic' and Section 6.2 lists this as an advantage over syllable-based formulas. However, the entire evaluation is on English texts only. Compression algorithms may behave differently on languages with different morphological structures, writing systems, or redundancy patterns. For example, agglutinative languages (Turkish, Finnish) or character-based languages (Chinese) may have different compressibility patterns. Without evaluation on non-English texts, the language-agnostic claim is speculation.
  Action: Either: (1) Evaluate on non-English readability datasets to support the language-agnostic claim (even 1-2 languages would help); (2) Remove or weaken the language-agnostic claim to 'potentially language-agnostic in theory' and acknowledge the need for validation; (3) Discuss why compression might work across languages (information-theoretic argument) but note this remains to be empirically verified. Option 2 is acceptable if combined with real-data evaluation on English benchmarks.
- [MINOR] (methodology) The regression analysis in Table 2 and Section 5.2 has a methodological issue: the dependent variable (target readability score) and some independent variables (traditional metrics) may be measuring the same underlying construct using similar features. For example, if the target score is correlated with sentence length, and Flesch-Kincaid also uses sentence length, the high R² when combining compression + traditional metrics may simply reflect double-counting the same features rather than capturing complementary signals. The paper should analyze feature importance and collinearity more carefully.
  Action: Add a collinearity analysis: (1) Compute correlation matrix between all predictors (compression ratios, traditional metrics, text length); (2) Compute Variance Inflation Factors (VIF) to check for multicollinearity; (3) Use feature ablation to show which metrics contribute unique information. This would strengthen the claim that compression captures a 'different signal' than traditional metrics.
- [MINOR] (clarity) The paper is somewhat misleading about the evaluation data. The abstract states 'We evaluate this hypothesis on a dataset of 300 texts with known readability scores' without mentioning these are synthetic. Section 1 (Introduction) says 'We conduct experiments on a dataset of 300 texts with varying readability levels' also without disclosing synthetic origin. Only later (Section 4.1) does the paper reveal 'The experiment uses a synthetic dataset'. This structure gives readers the impression of real-data validation until they read deep into the paper.
  Action: Restructure to be transparent upfront: (1) Add 'synthetic' to abstract: '...on a synthetic dataset of 300 texts...'; (2) In introduction, add a sentence after describing the experiment: 'Note: This initial evaluation uses synthetic texts; validation on real benchmarks is presented in Section X' (or acknowledge as limitation); (3) Consider moving the synthetic data description earlier (end of Section 3) rather than burying in Section 4.1.
- [MINOR] (evidence) The paper references artifact art_QwBDxq5baS6t which collected 4 real readability datasets (14,629 examples), but the experiment didn't use them. The paper says 'validation on larger benchmarks (CommonLit, WeeBit) is needed' (Section 6.4, Limitation #1) as if this is future work, but the data is already collected. This is a missed opportunity to provide real-data validation.
  Action: Use the collected datasets! The experiment artifact (art_O2372eBa8baH) should be re-run on the real datasets from art_QwBDxq5baS6t. This would address the major concern about synthetic data evaluation and potentially strengthen the paper significantly. If there's a reason the datasets couldn't be used (format issues, licensing), explain this in the paper.
- [MINOR] (rigor) The paper doesn't report confidence intervals or statistical significance corrections for multiple comparisons. With 9 metrics × 2 correlation types (Pearson, Spearman) = 18 correlation tests, there's risk of finding significant results by chance. Also, the p-values are extremely small ('< 1e-78') which suggests the sample size may be insufficiently diverse or the data has structural issues.
  Action: Add bootstrap confidence intervals for all correlation estimates (report as 'r = 0.96 [95% CI: 0.94-0.97]'). Consider applying Bonferroni or FDR correction for multiple comparisons, though with p < 1e-78 this is likely not necessary. The extreme p-values actually support the concern that the data is synthetic/artificial.
</reviewer_feedback>

<task>
Generate 1 research strategy for THIS iteration.

**ARTIFACT LIMIT: Each strategy may contain AT MOST 3 artifact directions.** Focus on the highest-impact artifacts. Quality over quantity.

Each strategy should:
1. Define a clear OBJECTIVE - what novel contribution we're building toward
2. Plan artifacts to execute NOW - specify type, objective, approach, and depends_on for each
3. Account for parallel execution - all strategies and all planned artifacts run simultaneously, their artifacts are combined into one shared pool


</task><user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>

---

Output the result as JSON to: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_2/gen_strat/gen_strat_1/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "ArtifactDep": {
      "description": "A single dependency on an existing artifact, with a short type label.\n\n``id`` and ``label`` are LLM-generated at strategy time. ``label`` is free-text but\nshort \u2014 a word or two naming the type of dependency, not a sentence.\n\n``relation_type`` and ``relation_rationale`` are populated later, in upd_hypo,\nusing the MultiCite citation-function typology (Lauscher et al., NAACL 2022).\nThey are absent at strategy time and may stay absent for legacy runs.",
      "properties": {
        "id": {
          "description": "ID of an existing artifact this artifact depends on",
          "title": "Id",
          "type": "string"
        },
        "label": {
          "description": "Short free-text label naming the type of this dependency (a word or two, not a sentence)",
          "title": "Label",
          "type": "string"
        }
      },
      "required": [
        "id",
        "label"
      ],
      "title": "ArtifactDep",
      "type": "object"
    },
    "ArtifactDirection": {
      "description": "High-level direction for an artifact to execute this iteration.\n\nID is code-assigned (LLMPrompt only \u2014 visible in prompts, not LLM-generated).",
      "properties": {
        "type": {
          "description": "Type of artifact to create",
          "enum": [
            "experiment",
            "research",
            "proof",
            "evaluation",
            "dataset"
          ],
          "title": "Type",
          "type": "string"
        },
        "objective": {
          "description": "What we want to achieve with this artifact",
          "title": "Objective",
          "type": "string"
        },
        "approach": {
          "description": "High-level direction/method",
          "title": "Approach",
          "type": "string"
        },
        "depends_on": {
          "description": "Existing artifacts this depends on, each with a short type label",
          "items": {
            "$ref": "#/$defs/ArtifactDep"
          },
          "title": "Depends On",
          "type": "array"
        }
      },
      "required": [
        "type",
        "objective",
        "approach"
      ],
      "title": "ArtifactDirection",
      "type": "object"
    },
    "Strategy": {
      "description": "A research strategy.\n\nContent fields have LLMPrompt + LLMStructOut markers.\n``id`` is code-assigned (LLMPrompt only \u2014 visible in prompts, not LLM-generated).\n\nID format: gen_strat_idx{N}",
      "properties": {
        "title": {
          "description": "Strategy name in plain, everyday language \u2014 short and jargon-free so a non-expert grasps it at a glance and it fits the run visualizations. Aim for about 4-8 words (~40 characters).",
          "title": "Title",
          "type": "string"
        },
        "objective": {
          "description": "The novel contribution we're building toward",
          "title": "Objective",
          "type": "string"
        },
        "rationale": {
          "description": "Why this strategy is promising",
          "title": "Rationale",
          "type": "string"
        },
        "artifact_directions": {
          "description": "Artifacts to execute THIS iteration",
          "items": {
            "$ref": "#/$defs/ArtifactDirection"
          },
          "title": "Artifact Directions",
          "type": "array"
        },
        "expected_outcome": {
          "description": "What we'll have after this iteration's artifacts complete",
          "title": "Expected Outcome",
          "type": "string"
        },
        "summary": {
          "default": "",
          "description": "Brief summary of the strategy and its expected contribution",
          "title": "Summary",
          "type": "string"
        }
      },
      "required": [
        "title",
        "objective",
        "rationale",
        "artifact_directions",
        "expected_outcome"
      ],
      "title": "Strategy",
      "type": "object"
    }
  },
  "description": "Top-level wrapper for LLM strategy generation output.",
  "properties": {
    "strategies": {
      "description": "List of generated strategies",
      "items": {
        "$ref": "#/$defs/Strategy"
      },
      "title": "Strategies",
      "type": "array"
    }
  },
  "required": [
    "strategies"
  ],
  "title": "Strategies",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_2/gen_strat/gen_strat_1/.sdk_openhands_agent_struct_out.json`.
````

### [2] HUMAN-USER prompt · 2026-07-09 02:15:46 UTC

```
Propose a simple, novel ML method for scoring text readability and validate it.
```
