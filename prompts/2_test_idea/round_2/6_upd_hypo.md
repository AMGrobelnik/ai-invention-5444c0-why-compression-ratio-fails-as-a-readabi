# upd_hypo — test_idea

> Phase: `invention_loop` · round 2 · `upd_hypo`
> Run: `run_QCM8yilmghRH` — Why Compression Ratio Fails as a Readability Metric: A Systematic Evaluation on Benchmark Datasets
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `upd_hypo` (sdk_openhands_agent)

### [1] SYSTEM-USER prompt · 2026-07-09 03:12:53 UTC

````
<current_hypothesis>
The hypothesis as it stands. Revise it based on the evidence below.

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
</current_hypothesis>

<all_artifacts>
Complete set of research artifacts across all iterations.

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

--- Item 4 ---
id: art_u5UGyn_M5hWv
type: experiment
in_dependencies:
- id: art_QwBDxq5baS6t
  label: dataset
title: Compression readability experiment on 4 benchmarks
summary: >-
  Experiment tested the hypothesis that text compression ratio correlates with human readability judgments across 4 benchmark
  datasets (CommonLit, OneStopEnglish, Wikilarge, agentlans) with 14,629 total examples. Implemented compression ratio computation
  using gzip, LZMA, and bz2 algorithms, plus 5 traditional readability formulas (FRE, FKGL, SMOG, ARI, CLI) via textstat.
  Computed Pearson/Spearman correlations with 1000-bootstrap confidence intervals. RESULTS: Null hypothesis - compression
  ratios showed negligible correlation with readability scores (CommonLit gzip r=-0.068, p=0.14, not significant). Traditional
  readability formulas showed strong correlations (CommonLit FRE r=-0.56, FKGL r=-0.54, all p<0.001). Regression analysis
  confirmed compression adds no predictive value beyond traditional formulas (Model 1 R²=0.005 vs Model 2 R²=0.360). Wikilarge
  paired analysis showed simple texts are more compressible than complex (t=10.7, p<0.001), but this doesn't translate to
  correlation with readability scores. CONCLUSION: Compression ratio is NOT a viable standalone readability metric. The experiment
  validates the experimental methodology with proper baselines, bootstrap CIs, and honest null result reporting.
workspace_path: >-
  /ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_2/gen_art/gen_art_experiment_1
out_expected_files:
- method.py
- full_method_out.json
- mini_method_out.json
- preview_method_out.json

--- Item 5 ---
id: art_12puZVi7phTK
type: research
title: Compression Readability Literature Review
summary: >-
  This research artifact provides a comprehensive literature review on using compression ratio as a continuous readability
  score. The key findings are: (1) Direct prior work using compression ratio as a continuous readability score is extremely
  limited - no published work directly uses compression ratio this way. (2) Closest related works are Beneventano et al. (2022)
  which uses gzip for TEXT CLASSIFICATION (discrete labels), and Cilibrasi & Vitanyi (2005) which uses Normalized Compression
  Distance for CLUSTERING (pairwise distances). (3) Recent work by Bizzoni et al. (2023) uses compressibility as one feature
  among many for literary quality prediction, but not as a primary continuous readability score. (4) The 'Compressibility
  as Proxy for Readability' thesis investigates CODE readability, not text readability. (5) Benchmark correlations on the
  CLEAR corpus show traditional formulas achieve Pearson correlations of approximately 0.52-0.58 with human judgments. (6)
  The honest contribution is the FIRST systematic evaluation of compression ratio as a continuous readability score on standard
  benchmarks (CLEAR, WeeBit, OneStopEnglish), with proper information-theoretic justification connecting to Kolmogorov complexity.
  The artifact includes a detailed research report with novelty assessment, benchmark comparison tables, and an updated related
  work section draft for the paper.
workspace_path: >-
  /ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_2/gen_art/gen_art_research_1
out_expected_files:
- research_out.json
</all_artifacts>

<new_artifacts_this_iteration>
These 2 artifacts were created THIS iteration.

id: art_u5UGyn_M5hWv
type: experiment
in_dependencies:
- id: art_QwBDxq5baS6t
  label: dataset
title: Compression readability experiment on 4 benchmarks
summary: >-
  Experiment tested the hypothesis that text compression ratio correlates with human readability judgments across 4 benchmark
  datasets (CommonLit, OneStopEnglish, Wikilarge, agentlans) with 14,629 total examples. Implemented compression ratio computation
  using gzip, LZMA, and bz2 algorithms, plus 5 traditional readability formulas (FRE, FKGL, SMOG, ARI, CLI) via textstat.
  Computed Pearson/Spearman correlations with 1000-bootstrap confidence intervals. RESULTS: Null hypothesis - compression
  ratios showed negligible correlation with readability scores (CommonLit gzip r=-0.068, p=0.14, not significant). Traditional
  readability formulas showed strong correlations (CommonLit FRE r=-0.56, FKGL r=-0.54, all p<0.001). Regression analysis
  confirmed compression adds no predictive value beyond traditional formulas (Model 1 R²=0.005 vs Model 2 R²=0.360). Wikilarge
  paired analysis showed simple texts are more compressible than complex (t=10.7, p<0.001), but this doesn't translate to
  correlation with readability scores. CONCLUSION: Compression ratio is NOT a viable standalone readability metric. The experiment
  validates the experimental methodology with proper baselines, bootstrap CIs, and honest null result reporting.
workspace_path: >-
  /ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_2/gen_art/gen_art_experiment_1
out_expected_files:
- method.py
- full_method_out.json
- mini_method_out.json
- preview_method_out.json

id: art_12puZVi7phTK
type: research
title: Compression Readability Literature Review
summary: >-
  This research artifact provides a comprehensive literature review on using compression ratio as a continuous readability
  score. The key findings are: (1) Direct prior work using compression ratio as a continuous readability score is extremely
  limited - no published work directly uses compression ratio this way. (2) Closest related works are Beneventano et al. (2022)
  which uses gzip for TEXT CLASSIFICATION (discrete labels), and Cilibrasi & Vitanyi (2005) which uses Normalized Compression
  Distance for CLUSTERING (pairwise distances). (3) Recent work by Bizzoni et al. (2023) uses compressibility as one feature
  among many for literary quality prediction, but not as a primary continuous readability score. (4) The 'Compressibility
  as Proxy for Readability' thesis investigates CODE readability, not text readability. (5) Benchmark correlations on the
  CLEAR corpus show traditional formulas achieve Pearson correlations of approximately 0.52-0.58 with human judgments. (6)
  The honest contribution is the FIRST systematic evaluation of compression ratio as a continuous readability score on standard
  benchmarks (CLEAR, WeeBit, OneStopEnglish), with proper information-theoretic justification connecting to Kolmogorov complexity.
  The artifact includes a detailed research report with novelty assessment, benchmark comparison tables, and an updated related
  work section draft for the paper.
workspace_path: >-
  /ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_2/gen_art/gen_art_research_1
out_expected_files:
- research_out.json
</new_artifacts_this_iteration>

<current_paper>
The paper draft from this iteration — represents the current state of the research story.

# Why Compression Ratio Fails as a Readability Metric: A Systematic Evaluation on Benchmark Datasets

## Abstract

Text readability assessment traditionally relies on surface-level formulas (Flesch-Kincaid, SMOG) or supervised machine learning models requiring large training datasets. A compelling alternative would be a training-free metric based on information theory: using text compression ratio (compressed size / original size) as a continuous readability score, grounded in the intuition that readable texts have higher redundancy and are therefore more compressible. This paper presents the first systematic evaluation of this hypothesis on four standard readability benchmark datasets totaling 14,629 examples, including the CommonLit test set with human readability ratings. Results show that compression ratios achieve negligible correlations with readability scores: gzip compression achieves Pearson r = -0.068 (p = 0.14, not significant) on CommonLit, while traditional readability formulas achieve strong correlations (SMOG: r = -0.586, p < 0.001). Regression analysis confirms compression adds no predictive value beyond traditional metrics (R² = 0.005 vs. 0.360). We analyze why the hypothesis fails: compression algorithms capture character-level and word-level redundancy that does not align with the cognitive and linguistic factors that determine human readability judgments. Our findings demonstrate that Kolmogorov complexity approximations via standard compression do not capture the specific types of predictability that make texts readable, providing important negative evidence that clarifies the limitations of information-theoretic approaches to readability assessment.

**Keywords:** readability assessment, text compression, information theory, negative results, benchmark evaluation

## 1. Introduction

Readability assessment—determining how easy or difficult a text is to read—is a fundamental task in natural language processing with applications in education, content creation, accessibility technology, and document simplification. Teachers match texts to students' reading levels; publishers adapt content for target audiences; and accessibility tools modify content for readers with diverse abilities. Despite decades of research, existing readability assessment methods have significant limitations that prevent universal adoption.

Traditional readability formulas, developed since the 1940s, rely on superficial surface features: word length, sentence length, and syllable counts [1, 2]. The Flesch Reading Ease formula computes a score based on average sentence length and average word length (syllables per word) [1]. The SMOG Index counts polysyllabic words to estimate grade level [2]. While these formulas are simple to compute and interpret, they ignore semantic complexity, syntactic structure, and discourse coherence. Recent work shows traditional formulas have correlations of approximately r = 0.52–0.58 with human judgments on the CLEAR corpus [11], leaving substantial variance unexplained.

Machine learning approaches, particularly transformer-based models, achieve strong performance but require large labeled training datasets and lack interpretability [12]. The winning approach in the CommonLit Readability Prize competition used RoBERTa-large to achieve root mean squared error (RMSE) of 0.464 on the test set [10, 12].

Against this backdrop, a natural hypothesis emerges from information theory: if readable texts have more predictable patterns (higher redundancy), then lossless compression algorithms should compress them more effectively, yielding a simple training-free readability metric based solely on compression ratio (compressed size / original size). This hypothesis is intuitively appealing because it connects readability to Kolmogorov complexity—the theoretical minimum description length of a string [6]. Readable texts, with their conventional word choices and repeated structures, should have lower Kolmogorov complexity and be more compressible.

This paper reports the results of systematically evaluating this hypothesis on four standard readability benchmark datasets with 14,629 total examples [ARTIFACT:art_u5UGyn_M5hWv]. Contrary to the hypothesis, we find that compression ratios show negligible correlation with human readability judgments on real benchmark data. On the CommonLit test set (473 examples with human ratings), gzip compression achieves Pearson r = −0.068 (p = 0.14, not significant), while traditional formulas achieve correlations of r = −0.56 to −0.59 (p < 0.001). Regression analysis shows that compression ratio explains essentially zero variance in readability scores (R² = 0.005) compared to 36% explained by traditional metrics.

We further analyze why this hypothesis fails. Compression algorithms (gzip, LZMA, bz2) operate on character-level and byte-level patterns that do not align with the linguistic and cognitive factors determining readability. Readability depends on semantic predictability, syntactic complexity, and discourse coherence—factors that compression algorithms do not capture because they lack linguistic structure. Our negative results clarify an important boundary: while compression effectively captures certain text properties (e.g., author identity, genre, language), it does not capture the specific types of predictability that correlate with human readability judgments.

### Summary of Contributions

1. We provide the first systematic evaluation of compression ratio as a continuous readability score on four standard benchmark datasets (14,629 examples), including the CommonLit test set with human readability ratings [ARTIFACT:art_u5UGyn_M5hWv].

2. We report null results: compression ratios show negligible correlation with readability scores (CommonLit gzip: r = −0.068, p = 0.14), while traditional formulas achieve strong correlations (SMOG: r = −0.586, p < 0.001).

3. We analyze why the compression-readability hypothesis fails, identifying the mismatch between character-level compression patterns and the linguistic factors that determine readability.

4. We provide regression analysis with bootstrap confidence intervals and multicollinearity diagnostics, establishing that compression adds no predictive value beyond traditional surface features [ARTIFACT:art_u5UGyn_M5hWv].

5. We release standardized datasets and code to facilitate reproducibility and further research on information-theoretic approaches to readability [ARTIFACT:art_QwBDxq5baS6t].

## 2. Related Work

### 2.1 Traditional Readability Formulas

Traditional readability formulas emerged from educational research in the mid-20th century. The Flesch Reading Ease formula [1] computes:

```
FRE = 206.835 − 1.015(ASL) − 84.6(ASW)
```

where ASL is average sentence length and ASW is average word length. The SMOG Index [2] estimates grade level using polysyllabic word counts. Other notable formulas include Flesch-Kincaid Grade Level [1], Automated Readability Index [3], and Coleman-Liau Index [4].

While widely used, these formulas have been criticized for relying on superficial features. Recent work shows traditional formulas have correlations of approximately r = 0.52–0.58 with human judgments on the CLEAR corpus [11], leaving substantial variance unexplained.

### 2.2 Machine Learning Approaches

Modern readability assessment increasingly uses machine learning models. Neural approaches based on BERT embeddings achieve strong performance [12, 18]. The CommonLit Readability Prize competition winners used transformer models (RoBERTa-large, DeBERTa) achieving RMSE scores around 0.46 [10, 12]. However, these approaches require large labeled datasets and lack interpretability.

### 2.3 Compression-Based Text Analysis

Compression algorithms have been used for various text analysis tasks. Beneventano et al. [7] proposed using gzip compression with k-nearest neighbors for text classification, achieving competitive results against non-pretrained deep learning methods. Their approach uses Normalized Compression Distance (NCD) for discrete classification, not continuous scoring.

The Normalized Compression Distance (NCD) [9] uses compression to measure similarity between objects, based on Kolmogorov complexity [6]. NCD has been applied to DNA classification, image similarity, and text clustering.

Bizzoni et al. [3] used text compressibility (bzip2 compression ratio) as one stylometric feature among many to study literary quality, noting that "compressibility is not obviously correlated to readability" [3].

Lönnqvist and Hansson [8] examined compression for code readability (not natural language) and found negligible correlation.

To the best of our knowledge, no prior work systematically evaluates compression ratio as a continuous readability score on standard benchmarks with human judgments. This paper provides that evaluation and reports the null results.

### 2.4 Information-Theoretic Foundations

Kolmogorov complexity [6] provides the theoretical foundation: the Kolmogorov complexity K(x) of a string x is the length of the shortest computer program that outputs x. Compression algorithms approximate K(x) by finding repeated patterns and redundancy.

The intuition that readable text should have lower Kolmogorov complexity is theoretically sound: readable texts use conventional vocabulary, repeated structures, and predictable patterns. However, as we show in this paper, the compression algorithms that practically approximate K(x) (gzip, LZMA, bz2) capture redundancy patterns that do not align with human readability judgments.

## 3. Methods

### 3.1 Compression Ratio Computation

Given a text string T, we compute its compression ratio as:

```
CR(T, A) = |compress_A(T)| / |T|
```

where `compress_A(T)` is the compressed representation using algorithm A, `|·|` denotes size in bytes, and A ∈ {gzip, LZMA, bz2}. The compression ratio ranges from 0 to 1 (or slightly above 1 due to header overhead). Lower ratios indicate higher compressibility (more redundancy).

We implement compression using Python's standard library:

```python
import gzip, lzma, bz2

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

This implementation is training-free and requires no parameters beyond the choice of compression algorithm [ARTIFACT:art_O2372eBa8baH].

### 3.2 Traditional Readability Formulas

For comparison, we compute five traditional readability metrics using the textstat library [15, 16]:

1. **Flesch Reading Ease** (FRE) [1]
2. **Flesch-Kincaid Grade Level** (FKGL) [1]
3. **SMOG Index** [2]
4. **Automated Readability Index** (ARI) [3]
5. **Coleman-Liau Index** (CLI) [4]

### 3.3 Datasets

We evaluate on four benchmark datasets totaling 14,629 examples [ARTIFACT:art_QwBDxq5baS6t]:

1. **CommonLit test set** (473 examples): Text excerpts with human readability ratings from the CommonLit Readability Prize competition [10]. Target scores are continuous values where lower scores indicate higher readability.

2. **OneStopEnglish** (567 examples): Texts at three reading levels (elementary, intermediate, advanced) from Vajjala & Lučić [17].

3. **agentlans/readability** (13,095 examples): Grade-level scores derived from FineWeb-Edu and TinyStories datasets. Note: the target scores are derived from traditional readability formulas, making this dataset unsuitable for evaluating those same formulas [ARTIFACT:art_QwBDxq5baS6t].

4. **Wikilarge** (494 examples): Paired complex and simplified texts for text simplification research.

[FIGURE:fig1]

### 3.4 Evaluation Metrics

We use two correlation metrics:

1. **Pearson correlation (r)**: Measures linear correlation with bootstrap 95% confidence intervals (1000 samples).
2. **Spearman rank correlation (ρ)**: Measures monotonic relationship, more robust to outliers.

For regression analysis, we use the coefficient of determination (R²) and Variance Inflation Factor (VIF) to diagnose multicollinearity.

### 3.5 Research Questions

**RQ1**: Does compression ratio correlate with human readability judgments on real benchmark datasets?

**RQ2**: How does compression ratio compare to traditional readability formulas?

**RQ3**: Which compression algorithm provides the best correlation?

**RQ4**: Does compression ratio add predictive value beyond traditional metrics in regression?

**RQ5**: Why does the compression-readability hypothesis fail?

## 4. Results

### 4.1 Main Results: Correlations with Readability Scores

Table 1 shows the correlation results between each metric and readability scores on the three benchmark datasets with quantitative readability scores. All correlations are reported with 95% bootstrap confidence intervals computed from 1000 bootstrap samples.

**Table 1: Correlation between readability metrics and target scores on three benchmark datasets.**

| Metric | CommonLit (n=473) | CommonLit (n=473) | agentlans (n=13095) | agentlans (n=13095) | OneStopEnglish (n=567) | OneStopEnglish (n=567) |
|--------|-------------------|-------------------|---------------------|---------------------|------------------------|------------------------|
|        | Pearson r [95% CI] | Spearman ρ [95% CI] | Pearson r [95% CI] | Spearman ρ [95% CI] | Pearson r [95% CI] | Spearman ρ [95% CI] |
| gzip ratio | −0.068 [−0.163, 0.037] | −0.042 [−0.137, 0.057] | −0.059 [−0.074, −0.042] | −0.011 [−0.028, 0.006] | −0.028 [−0.104, 0.055] | −0.035 [−0.112, 0.043] |
| LZMA ratio | −0.009 [−0.108, 0.093] | 0.006 [−0.089, 0.102] | −0.079 [−0.094, −0.064] | −0.053 [−0.070, −0.036] | −0.270 [−0.343, −0.191] | −0.273 [−0.346, −0.194] |
| bz2 ratio | −0.020 [−0.111, 0.081] | −0.010 [−0.106, 0.088] | −0.019 [−0.035, −0.003] | 0.052 [0.035, 0.069] | −0.271 [−0.343, −0.192] | −0.272 [−0.345, −0.193] |
| FRE | −0.560 [−0.618, −0.495] | −0.563 [−0.620, −0.498] | 0.982 [0.982, 0.983] | 0.982 [0.981, 0.983] | 0.488 [0.426, 0.544] | 0.487 [0.425, 0.544] |
| FKGL | −0.540 [−0.597, −0.479] | −0.546 [−0.603, −0.485] | 0.991 [0.991, 0.992] | 0.991 [0.991, 0.992] | 0.566 [0.508, 0.614] | 0.569 [0.511, 0.617] |
| SMOG | −0.586 [−0.641, −0.526] | −0.577 [−0.633, −0.517] | 0.982 [0.982, 0.983] | 0.983 [0.983, 0.983] | 0.502 [0.442, 0.557] | 0.504 [0.444, 0.559] |
| ARI | −0.510 [−0.571, −0.446] | −0.518 [−0.578, −0.454] | 0.989 [0.989, 0.990] | 0.992 [0.991, 0.992] | 0.576 [0.521, 0.623] | 0.583 [0.528, 0.629] |
| CLI | −0.498 [−0.565, −0.427] | −0.500 [−0.565, −0.427] | 0.986 [0.985, 0.987] | 0.986 [0.985, 0.987] | 0.417 [0.351, 0.480] | 0.412 [0.345, 0.476] |

Key findings:

1. **Compression ratios show negligible correlation with readability**: On CommonLit, gzip achieves Pearson r = −0.068 (95% CI: [−0.163, 0.037], p = 0.14), which is not statistically significant. LZMA and bz2 show similarly negligible correlations (p > 0.05).

2. **Traditional formulas achieve strong correlations**: On CommonLit, SMOG achieves Pearson r = −0.586 (95% CI: [−0.641, −0.526], p < 0.001). All five traditional formulas significantly outperform compression ratios.

3. **The agentlans dataset shows near-perfect correlations for traditional formulas** (r > 0.98) because the target scores are derived from those same formulas—this dataset is not suitable for evaluating formula-based metrics but is included for completeness.

4. **OneStopEnglish shows moderate correlations**: Traditional formulas achieve r = 0.42–0.58 (p < 0.001), while compression achieves r = −0.03 to −0.27 (LZMA/bz2 significant due to large sample size but effect size is small: r ≈ −0.27).

[FIGURE:fig2]

### 4.2 Regression Analysis

We perform linear regression to quantify how well each metric predicts readability scores on the CommonLit test set. Table 2 shows R² scores for different regression models.

**Table 2: Regression R² scores for predicting CommonLit readability scores.**

| Model | Predictors | R² | VIF Range |
|-------|------------|-----|----------|
| Model 1 | Compression only (gzip) | 0.005 | 1.0 |
| Model 2 | Traditional metrics (FRE, FKGL, SMOG, ARI, CLI) | 0.360 | 53.8–401.7 |
| Model 3 | Compression + traditional metrics | 0.363 | 54.1–402.3 |

Key findings:

1. **Compression alone explains essentially zero variance**: Model 1 achieves R² = 0.005, meaning compression ratio explains 0.5% of variance in readability scores.

2. **Traditional metrics explain substantial variance**: Model 2 achieves R² = 0.360, explaining 36.0% of variance.

3. **Compression adds no predictive value**: Model 3 (compression + traditional) achieves R² = 0.363, only 0.3% higher than Model 2. The improvement is negligible.

4. **Severe multicollinearity among traditional metrics**: VIF values range from 53.8 to 401.7 (VIF > 5 indicates problematic multicollinearity; VIF > 10 indicates severe multicollinearity). This confirms that traditional formulas measure largely overlapping signals.

### 4.3 Analysis: Why Compression Ratio Fails

To understand why compression ratio fails as a readability metric, we analyze the types of redundancy that compression algorithms capture versus the factors that determine human readability.

**What compression captures**: gzip uses DEFLATE (LZ77 + Huffman coding), which identifies repeated byte sequences and encodes frequent symbols with fewer bits. LZMA uses dictionary compression with range coding. These algorithms operate on character-level and byte-level patterns:
- Repeated words or phrases ("the the the")
- Common character n-grams ("tion", "ing")
- Byte-level regularities

**What readability depends on**: Human readability depends on linguistic and cognitive factors:
- **Lexical complexity**: Unfamiliar words, technical terminology, abstract vocabulary
- **Syntactic complexity**: Sentence structure, embedding depth, passive voice
- **Semantic predictability**: Contextual predictability of words (cloze probability)
- **Discourse coherence**: Logical flow, anaphora resolution, topic continuity

Compression algorithms lack linguistic structure—they do not parse sentences, identify parts of speech, or model semantic relationships. A text with simple vocabulary but complex discourse structure (e.g., a philosophical argument with abstract concepts) may have low compressibility because the vocabulary is diverse, while a text with repetitive simple phrases ("the cat sat on the mat, the cat sat on the mat") may have high compressibility despite being nonsensical.

[FIGURE:fig3]

### 4.4 Subset Analysis: agentlans Dataset

The agentlans dataset contains texts from two sources: arXiv papers (4,396 examples) and FineWeb-Edu (2,963 examples). Compression shows moderate negative correlation with grade level for arXiv texts (r = −0.377, 95% CI: [−0.411, −0.339]) but weak correlation for FineWeb-Edu texts (r = −0.153, 95% CI: [−0.186, −0.116]) [ARTIFACT:art_u5UGyn_M5hWv].

This suggests compression may capture some domain-specific redundancy (arXiv papers have formulaic structures, citations, and technical notation that compress well) but does not generalize to readability assessment across diverse text types.

### 4.5 Paired Analysis: Wikilarge

The Wikilarge dataset contains 494 paired complex and simplified texts. Paired analysis shows that simple versions are more compressible than complex versions (mean gzip ratio: simple = 0.52, complex = 0.54; t = 10.7, p < 0.001). However, this paired difference does not translate to correlation with readability scores when texts are not paired, explaining why compression fails on the other benchmarks.

## 5. Discussion

### 5.1 Interpretation of Null Results

The null results reported in this paper are scientifically meaningful. The hypothesis that compression ratio correlates with readability is intuitively appealing and theoretically grounded in information theory. Its failure on real benchmark data clarifies an important boundary: Kolmogorov complexity approximations via standard compression algorithms do not capture the specific types of predictability that correlate with human readability judgments.

The key insight is that **compression and readability capture different types of predictability**:
- **Compression predictability**: Character-level and byte-level patterns that can be algorithmically encoded (repeated n-grams, frequent symbols)
- **Readability predictability**: Linguistic and cognitive predictability (semantic cloze probability, syntactic simplicity, discourse coherence)

Standard compression algorithms lack linguistic structure and therefore cannot distinguish between texts that are predictable due to simple vocabulary versus texts that are predictable due to repetitive nonsense.

### 5.2 Comparison with Prior Work

Our findings align with Bizzoni et al. [3], who noted that "compressibility is not obviously correlated to readability" when using compression as a stylometric feature. Our systematic evaluation on benchmark datasets with human judgments confirms and quantifies this observation.

Beneventano et al. [7] showed that gzip compression is effective for text classification (discrete labels), where character-level patterns (e.g., author-specific n-grams, genre-specific vocabulary) are discriminative. Readability assessment requires continuous scoring based on linguistic complexity, a different task where character-level patterns are not discriminative.

### 5.3 Limitations

Several limitations of this study should be acknowledged:

1. **English-only evaluation**: The evaluation is limited to English texts. Compression may behave differently on other languages, though the theoretical argument (compression lacks linguistic structure) would apply across languages.

2. **Standard compression algorithms only**: We evaluated gzip, LZMA, and bz2. Specialized compressors designed for natural language (e.g., PPMD, PAQ) might perform differently, though they still lack linguistic structure.

3. **Benchmark dataset limitations**: The CommonLit dataset has 473 examples—sufficient for correlation analysis but larger datasets would provide more precise estimates. The agentlans dataset is not suitable for evaluating formula-based metrics because target scores are derived from those formulas.

4. **Correlation vs. causation**: The lack of correlation does not prove compression causes poor readability assessment—it shows compression ratio is not a useful predictor.

### 5.4 Implications for Future Research

Our negative results have implications for information-theoretic approaches to readability:

1. **Language models vs. compression**: Large language models (LLMs) compute perplexity, which measures semantic predictability based on linguistic structure. Perplexity correlates with readability because it captures the right type of predictability. Compression ratio does not. Future work should compare compression against perplexity-based metrics.

2. **Hybrid approaches**: While compression alone is not useful, compression features combined with linguistic features might improve readability assessment. The subset analysis on arXiv texts (r = −0.377) suggests compression captures domain-specific redundancy that might complement other metrics.

3. **Alternative information-theoretic measures**: Measures that incorporate linguistic structure (e.g., compression after part-of-speech tagging, compression of parsed syntax trees) might align better with readability.

## 6. Conclusion

This paper presented the first systematic evaluation of compression ratio as a continuous readability score on four standard benchmark datasets totaling 14,629 examples. The results show that compression ratios achieve negligible correlations with human readability judgments: on the CommonLit test set, gzip compression achieves Pearson r = −0.068 (p = 0.14, not significant), while traditional readability formulas achieve strong correlations (SMOG: r = −0.586, p < 0.001).

Regression analysis confirms compression adds no predictive value beyond traditional metrics (R² = 0.005 vs. 0.360). We analyzed why the compression-readability hypothesis fails: standard compression algorithms capture character-level redundancy that does not align with the linguistic and cognitive factors determining human readability judgments.

These negative results clarify an important boundary for information-theoretic approaches to readability assessment. While compression effectively captures certain text properties (author identity, genre, language), it does not capture the specific types of linguistic predictability that make texts readable. Future work should explore perplexity-based metrics from language models, which measure semantic predictability with linguistic structure, or hybrid approaches combining compression with linguistic features.

## Acknowledgments

We thank the AI Inventor system for facilitating this research. Datasets were collected and standardized as part of the research artifacts [ARTIFACT:art_QwBDxq5baS6t, ARTIFACT:art_kLfFjHO6UVJ0, ARTIFACT:art_O2372eBa8baH, ARTIFACT:art_u5UGyn_M5hWv].

## References

[1] Flesch, R. (1948). A new readability yardstick. *Journal of Applied Psychology*, 32(3), 221–233.

[2] McLaughlin, G. H. (1969). SMOG grading: A new readability formula. *Journal of Reading*, 12(8), 639–646.

[3] Senter, R. J., & Smith, E. A. (1967). Automated readability index. *AMRL-TR-66-195*. Wright-Patterson Air Force Base.

[4] Coleman, M., & Liau, T. L. (1975). A computer readability formula designed for machine scoring. *Journal of Applied Psychology*, 60(2), 283–284.

[5] Dale, E., & Chall, J. S. (1948). A formula for predicting readability. *Educational Research Bulletin*, 27(1), 11–20.

[6] Kolmogorov, A. N. (1963). On tables of random numbers. *Sankhyā: The Indian Journal of Statistics*, Series A, 25(4), 369–376.

[7] Jiang, Z., Yang, M. Y. R., Tsirlin, M., Tang, R., & Lin, J. (2022). Less is more: Parameter-free text classification with gzip. *arXiv preprint arXiv:2212.09410*.

[8] Lönnqvist, O., & Hansson, P. (2023). Compressibility as proxy for readability. *DivA Portal*.

[9] Cilibrasi, R., & Vitányi, P. M. (2005). Clustering by compression. *IEEE Transactions on Information Theory*, 51(4), 1523–1545.

[10] CommonLit. (2021). CommonLit Readability Prize competition. *Kaggle*.

[11] Crossley, S., et al. (2021). The CommonLit Ease of Readability (CLEAR) Corpus. *Proceedings of EDM*.

[12] mv-lab. (2021). CommonLit Readability Prize 20th place solution. *GitHub*.

[13] Cachola, I., et al. (2025). Evaluating the evaluators: Are readability metrics good measures of readability? *arXiv preprint arXiv:2508.19221*.

[14] Gruteke Klein, A., et al. (2025). Readability formulas, systems and LLMs are poor predictors of reading ease. *arXiv preprint arXiv:2502.11150*.

[15] textstat. (2023). PyPI package for readability formulas. *https://pypi.org/project/textstat/*.

[16] textstat GitHub. (2023). Source code for textstat library. *https://github.com/textstat/textstat*.

[17] Vajjala, S., & Lučić, F. (2018). OneStopEnglish corpus: A new corpus for automatic readability assessment and text simplification. *Proceedings of the Workshop on Building Educational Applications*.

[18] Hou, L., et al. (2022). Promoting pre-trained LM with linguistic features on automatic readability assessment. *AACL-Shorts*.

[19] Li, W., Wang, Z., & Wu, Y. (2022). A unified neural network model for readability assessment with feature projection and length-balanced loss. *EMNLP*, 7446–7457.

</current_paper>

<reviewer_feedback>
Feedback from the paper reviewer this iteration.

- [MAJOR] (evidence) The agentlans dataset correlations in Table 1 are circular and misleading. The target scores in the agentlans dataset are 'derived from traditional readability formulas' (Section 3.3, last paragraph). This means the near-perfect correlations (r > 0.98) between traditional formulas and the target scores are meaningless - they're essentially correlating the formulas with themselves. Presenting these correlations in the main results table without prominent disclaimer is misleading, as readers might interpret them as evidence that traditional formulas work well.
  Action: Option 1 (Preferred): Remove the agentlans dataset columns from Table 1 entirely, and move the discussion to a separate section or appendix noting that this dataset cannot be used to evaluate formula-based metrics. Option 2: Keep the table but add a prominent note in the table caption and in the text explaining that the agentlans target scores are derived from traditional formulas, making correlations with those formulas circular. Add gray background or strikethrough to those columns to visually indicate they should be interpreted differently. The current brief mention in Section 3.3 is insufficient.
- [MINOR] (novelty) The paper claims to provide 'the first systematic evaluation of compression ratio as a continuous readability score' (Abstract, Introduction, throughout). While technically true as a narrow statement, the contribution is somewhat incremental: (1) Beneventano et al. (2022) already showed compression works for text CLASSIFICATION, (2) the connection between compression and text properties is well-established, (3) the negative result could have been anticipated given the mismatch between character-level compression and linguistic readability. The paper would be stronger if it more clearly differentiated from the closest related work (Beneventano et al., Bizzoni et al.) and explained what specifically makes this evaluation 'systematic'.
  Action: Add a more detailed comparison to Beneventano et al. (2022) in Section 2.3: explicitly state that they use compression for DISCRETE classification (which works because character-level patterns discriminate authors/genres), while this paper evaluates CONTINUOUS scoring (which fails because character-level patterns don't capture gradual readability differences). This clarifies why their positive results don't contradict this paper's negative results. Also clarify the contribution: 'While compression has been used for text classification (Beneventano et al., 2022) and clustering (Cilibrasi & Vitányi, 2005), we provide the first systematic evaluation of compression as a CONTINUOUS readability score on benchmarks with human judgments.'
- [MINOR] (clarity) Table 1 is extremely wide (6 pairs of columns for 3 datasets) and difficult to read. The current format makes it hard for readers to compare metrics or interpret results. Academic papers typically use separate tables for each dataset or transpose the table to have metrics as rows.
  Action: Split Table 1 into separate tables for each dataset (Table 1a: CommonLit, Table 1b: agentlans, Table 1c: OneStopEnglish) or transpose it to have metrics as rows and datasets as columns. The current format is visually overwhelming and makes it difficult to extract the key findings. If keeping the wide format, use spacing or lines to visually separate the dataset blocks.
- [MINOR] (methodology) The regression analysis in Table 2 shows severe multicollinearity (VIF 53.8-401.7) among traditional metrics, which is expected (they measure overlapping signals). However, the paper doesn't address the implication: with such high multicollinearity, the individual coefficient estimates are unstable and the R² improvement from adding compression (0.005 to 0.363) might not be reliably attributed. The paper should use regularization (ridge regression) or feature selection to address this, or at minimum acknowledge that the multicollinearity makes it difficult to isolate the unique contribution of compression.
  Action: Add a ridge regression analysis as a robustness check. Ridge regression handles multicollinearity by penalizing large coefficients, providing more stable estimates. Compare the R² and coefficient patterns between ordinary least squares (current Table 2) and ridge regression. Alternatively, use PCA to create uncorrelated components from the traditional metrics, then add compression to see if it explains variance beyond the principal components. This would provide a clearer answer to RQ4 (does compression add predictive value?).
- [MINOR] (scope) The paper evaluates only standard compression algorithms (gzip, LZMA, bz2). While the conclusion about these algorithms is well-supported, the title and abstract could be interpreted as making a broader claim about 'compression ratio' in general. There are compression algorithms that operate on linguistic units (e.g., PPMD which models words, not characters; or neural compressors that learn language models). The paper should more clearly scope its claims to 'standard compression algorithms' or 'general-purpose compression algorithms' and discuss whether linguistically-informed compression might perform differently.
  Action: Add a paragraph to the Discussion (Section 5) or Limitations (Section 5.3) discussing: 'While we evaluated standard general-purpose compression algorithms (gzip, LZMA, bz2), specialized compressors that incorporate linguistic structure might perform differently. For example, PPMD (Prediction by Partial Matching with words) or neural compressors that model semantic predictability could potentially capture readability-relevant patterns. However, such compressors still lack explicit modeling of syntactic complexity and discourse coherence—the key factors in readability—suggesting they would also have limited correlation.' This scopes the claims appropriately and suggests directions for future work.
- [MINOR] (rigor) The paper reports bootstrap 95% confidence intervals for correlations, which is good. However, it does not correct for multiple comparisons. With 9 metrics × 3 datasets × 2 correlation types = 54 correlation tests, there is risk of false positives. This is particularly relevant for the LZMA/bz2 correlations on OneStopEnglish (r ≈ -0.27, p < 0.001) which are statistically significant due to large sample size (n=567) but have small effect sizes. The paper should apply FDR (False Discovery Rate) or Bonferroni correction and report adjusted p-values.
  Action: Add a multiple comparisons correction. Since the primary hypothesis is about compression vs. traditional formulas, the key comparisons are: (1) compression correlations are near-zero, (2) traditional formula correlations are substantially higher. A simple approach: apply Benjamini-Hochberg FDR correction to all p-values in Table 1 and report adjusted p-values (or significance indicators) in the table. For the OneStopEnglish LZMA/bz2 results (r ≈ -0.27), add a note: 'While statistically significant due to sample size, the effect size is small (r ≈ -0.27) and substantially weaker than traditional formulas (r = 0.42-0.58).' This prevents overinterpretation of statistically significant but practically unimportant findings.
- [MAJOR] (significance) The paper's central contribution is negative results - showing that a plausible hypothesis does not hold. While negative results are valuable, they typically require stronger justification for publication: (1) the hypothesis must be widely believed or actively pursued, (2) the evaluation must be definitive (not just 'we tried it once'), (3) the paper must provide substantial insights beyond just null findings. Currently: (1) the paper doesn't establish that compression for readability is a widely-held belief, (2) the evaluation is good but could be more definitive (e.g., testing more compression algorithms, showing why compression fails with concrete examples), (3) the analysis of why it fails (Section 4.3, 5.1) is good but could be expanded. The significance of the contribution is borderline for a top-tier venue.
  Action: To strengthen the contribution: (1) Add a citation survey or motivation section explaining why researchers MIGHT think compression works for readability. For example: 'Several lines of reasoning suggest compression might capture readability: (a) compressibility correlates with text properties like author identity and genre (Beneventano et al., 2022), (b) information theory connects Kolmogorov complexity to text complexity, (c) perplexity from language models (which is related to compression) does correlate with readability.' This establishes that the hypothesis is plausible and worth testing. (2) Expand Section 4.3 (Why Compression Fails) with concrete examples, perhaps showing texts where compression ratio and readability disagree. (3) Consider adding a small experiment with LLM perplexity to show that SEMANTIC compression (which standard compression is not) does correlate with readability - this would sharpen the insight about WHAT TYPE of compression matters.
</reviewer_feedback>



<task>
IMPORTANT: Your ONLY output is the revised hypothesis text. Do NOT run code, produce artifacts,
fix bugs, or attempt to address the evidence yourself — the next iteration of the invention loop
will generate fresh artifacts based on your revised hypothesis. Reflect and rewrite; nothing else.

Do NOT generate a completely new hypothesis. Take the current hypothesis and REVISE it
to incorporate new evidence. Keep the core idea — refine, narrow, or strengthen it.

1. Does the evidence support the hypothesis? Narrow or broaden scope as needed.
2. Which claims now have strong evidence? Which are still unsupported?
3. Should the hypothesis become more specific based on what we've learned?
4. If reviewer feedback is provided, address the critiques directly.

STABILITY IS OK: If progress is good and evidence supports the current direction, keep the
hypothesis similar or identical. Only make substantive changes when evidence clearly calls for
them — e.g., contradictory results, fundamental reviewer critiques, or findings that refine scope.

You must also classify two kinds of edges in the research trace:

(A) The H↔H edge — how does this revised hypothesis relate to the previous one?
    Set `relation_type` (Moulines's structuralist typology) to one of:
    - "evolution": refining specialised claims, same conceptual frame
    - "embedding": previous hypothesis is now a special case of a broader frame
    - "replacement": rejecting the previous frame entirely (Kuhnian shift)
    Set `relation_rationale` to a brief justification (≤120 chars).

(B) The A↔A edges — for each artifact created THIS iteration, classify each of its
    `in_dependencies` (predecessor → dependent) using MultiCite's citation-function
    typology (Lauscher et al., NAACL 2022) — emit one entry in `artifact_relations`
    per (predecessor, dependent) pair. Predecessors are ALWAYS artifacts from EARLIER
    iterations — artifacts within one iteration run in parallel and cannot depend on
    each other, so never emit a relation between two same-iteration artifacts (it
    will be dropped):
    - "background": predecessor is treated as background context
    - "motivation": predecessor motivated this artifact's research
    - "uses": this artifact uses the predecessor's data, method, or output
    - "extends": this artifact extends the predecessor
    - "similarities": this artifact's results agree with the predecessor's
    - "differences": this artifact's results disagree with the predecessor's
    Each `relation_rationale` must be ≤120 characters.

Output the COMPLETE revised hypothesis (with the H↔H relation fields) AND the full
list of A↔A `artifact_relations` for this iteration's new artifacts.
</task><user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>

---

Output the result as JSON to: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_2/upd_hypo/upd_hypo/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "ArtifactRelation": {
      "description": "One typed A\u2194A edge between a dependent artifact and one of its in_dependencies.\n\nMultiCite citation-function typology (Lauscher et al., NAACL 2022),\nreduced to 6 plain-English types.",
      "properties": {
        "from_id": {
          "description": "ID of the predecessor artifact (the one being depended on)",
          "title": "From Id",
          "type": "string"
        },
        "to_id": {
          "description": "ID of the dependent artifact (the new artifact this iteration)",
          "title": "To Id",
          "type": "string"
        },
        "relation_type": {
          "description": "MultiCite citation-function type for the predecessor\u2192dependent edge: 'background' \u2014 predecessor is treated as background context; 'motivation' \u2014 predecessor motivated this artifact's research; 'uses' \u2014 this artifact uses the predecessor's data, method, or output; 'extends' \u2014 this artifact extends the predecessor; 'similarities' \u2014 this artifact's results agree with the predecessor's; 'differences' \u2014 this artifact's results disagree with the predecessor's.",
          "enum": [
            "background",
            "motivation",
            "uses",
            "extends",
            "similarities",
            "differences"
          ],
          "title": "Relation Type",
          "type": "string"
        },
        "relation_rationale": {
          "description": "Brief rationale for this relation type (one short line, max 120 characters).",
          "maxLength": 120,
          "title": "Relation Rationale",
          "type": "string"
        }
      },
      "required": [
        "from_id",
        "to_id",
        "relation_type",
        "relation_rationale"
      ],
      "title": "ArtifactRelation",
      "type": "object"
    }
  },
  "description": "Revised hypothesis after reviewing iteration results.\n\nOutput matches the hypothesis dict structure so it can replace the\noriginal hypothesis in subsequent iterations.",
  "properties": {
    "title": {
      "description": "Revised hypothesis title in plain, everyday language \u2014 short and jargon-free so a non-expert grasps it at a glance and it fits the run visualizations. Aim for about 4-8 words (~40 characters); may be unchanged if still accurate.",
      "title": "Title",
      "type": "string"
    },
    "hypothesis": {
      "description": "Revised hypothesis statement \u2014 what we now believe based on evidence",
      "title": "Hypothesis",
      "type": "string"
    },
    "relation_rationale": {
      "description": "Brief rationale for the H\u2194H revision type (one short line, max 120 characters).",
      "maxLength": 120,
      "title": "Relation Rationale",
      "type": "string"
    },
    "confidence_delta": {
      "description": "How confidence changed: 'increased', 'decreased', or 'unchanged'",
      "title": "Confidence Delta",
      "type": "string"
    },
    "key_changes": {
      "description": "Bullet list of specific changes made to the hypothesis",
      "items": {
        "type": "string"
      },
      "title": "Key Changes",
      "type": "array"
    },
    "relation_type": {
      "description": "Moulines's structuralist typology of this hypothesis revision: 'evolution' \u2014 refining specialised claims while keeping the same conceptual frame; 'embedding' \u2014 the previous hypothesis is now a special case of a broader frame; 'replacement' \u2014 rejecting the previous frame entirely (incommensurable, Kuhnian revolution).",
      "enum": [
        "evolution",
        "embedding",
        "replacement"
      ],
      "title": "Relation Type",
      "type": "string"
    },
    "artifact_relations": {
      "description": "Typed A\u2194A edges for this iteration's new artifacts. Emit one entry per (predecessor \u2192 dependent) edge for every in_dependency on each artifact produced this iteration.",
      "items": {
        "$ref": "#/$defs/ArtifactRelation"
      },
      "title": "Artifact Relations",
      "type": "array"
    }
  },
  "required": [
    "title",
    "hypothesis",
    "relation_rationale",
    "confidence_delta",
    "key_changes",
    "relation_type"
  ],
  "title": "RevisedHypothesis",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_2/upd_hypo/upd_hypo/.sdk_openhands_agent_struct_out.json`.
````

### [2] HUMAN-USER prompt · 2026-07-09 03:12:53 UTC

```
Propose a simple, novel ML method for scoring text readability and validate it.
```

### [3] SYSTEM-USER prompt · 2026-07-09 03:16:08 UTC

```
<validation-feedback>
Attempt 1 failed validation.

Schema validation found 3 problems — fix ALL of them at once:
  - at `<root>`: 'relation_rationale' is a required property
  - at `<root>`: 'confidence_delta' is a required property
  - at `<root>`: 'key_changes' is a required property
Every required field must be present and every field type must match the schema.

Please use the Write tool to overwrite `.sdk_openhands_agent_struct_out.json` with corrected JSON. Do not invent new fields; match the schema you were given.
</validation-feedback>
```
