# gen_full_paper — report_results

> Phase: `gen_paper_repo` · `gen_full_paper`
> Run: `run_QCM8yilmghRH` — Why Compression Ratio Fails as a Readability Metric: A Systematic Evaluation on Benchmark Datasets
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_full_paper` (sdk_openhands_agent)

### [1] SYSTEM-USER prompt · 2026-07-09 04:04:17 UTC

````
<workspace>
Your workspace: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace/`:
GOOD: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace/file.py`, `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>

<task>
Create a publication-ready top-conference LaTeX paper with BibTeX from <paper_text> and <available_figures>, compile to PDF.
</task>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<paper_text>
title: >-
  Why Compression Ratio Fails as a Readability Metric: A Systematic Evaluation on Benchmark Datasets
abstract: >-
  Text readability assessment traditionally relies on surface-level formulas (Flesch-Kincaid, SMOG) or supervised machine
  learning models requiring large training datasets. A compelling alternative would be a training-free metric based on information
  theory: using text compression ratio (compressed size / original size) as a continuous readability score, grounded in the
  intuition that readable texts have higher redundancy and are therefore more compressible. This paper presents the first
  systematic evaluation of this hypothesis on four standard readability benchmark datasets totaling 14,629 examples, including
  the CommonLit test set with human readability ratings. Results show that compression ratios achieve negligible correlations
  with readability scores: gzip compression achieves Pearson r = -0.068 (p = 0.14, not significant) on CommonLit, while traditional
  readability formulas achieve strong correlations (SMOG: r = -0.586, p < 0.001). Regression analysis confirms compression
  adds no predictive value beyond traditional metrics (R² = 0.005 vs. 0.360). We analyze why the hypothesis fails: compression
  algorithms capture character-level and word-level redundancy that does not align with the cognitive and linguistic factors
  that determine human readability judgments. Our findings demonstrate that Kolmogorov complexity approximations via standard
  compression do not capture the specific types of predictability that make texts readable, providing important negative evidence
  that clarifies the limitations of information-theoretic approaches to readability assessment.
paper_text: |
  # Why Compression Ratio Fails as a Readability Metric: A Systematic Evaluation on Benchmark Datasets

  ## Abstract

  Text readability assessment traditionally relies on surface-level formulas (Flesch-Kincaid, SMOG) or supervised machine learning models requiring large training datasets. A compelling alternative would be a training-free metric based on information theory: using text compression ratio (compressed size / original size) as a continuous readability score, grounded in the intuition that readable texts have higher redundancy and are therefore more compressible. This paper presents the first systematic evaluation of this hypothesis on four standard readability benchmark datasets totaling 14,629 examples, including the CommonLit test set with human readability ratings. Results show that compression ratios achieve negligible correlations with readability scores: gzip compression achieves Pearson r = -0.068 (p = 0.14, not significant) on CommonLit, while traditional readability formulas achieve strong correlations (SMOG: r = -0.586, p < 0.001). Regression analysis confirms compression adds no predictive value beyond traditional metrics (R² = 0.005 vs. 0.360). We analyze why the hypothesis fails: compression algorithms capture character-level and word-level redundancy that does not align with the cognitive and linguistic factors that determine human readability judgments. Our findings demonstrate that Kolmogorov complexity approximations via standard compression do not capture the specific types of predictability that make texts readable, providing important negative evidence that clarifies the limitations of information-theoretic approaches to readability assessment.

  **Keywords:** readability assessment, text compression, information theory, negative results, benchmark evaluation

  ## 1. Introduction

  Readability assessment—determining how easy or difficult a text is to read—is a fundamental task in natural language processing with applications in education, content creation, accessibility technology, and document simplification. Teachers match texts to students' reading levels; publishers adapt content for target audiences; and accessibility tools modify content for readers with diverse abilities. Despite decades of research, existing readability assessment methods have significant limitations that prevent universal adoption.

  Traditional readability formulas, developed since the 1940s, rely on superficial surface features: word length, sentence length, and syllable counts [1, 2]. The Flesch Reading Ease formula computes a score based on average sentence length and average word length (syllables per word) [1]. The SMOG Index counts polysyllabic words to estimate grade level [2]. While these formulas are simple to compute and interpret, they ignore semantic complexity, syntactic structure, and discourse coherence. Recent work shows traditional formulas have correlations of approximately r = 0.52–0.58 with human judgments on the CLEAR corpus [11], leaving substantial variance unexplained.

  Machine learning approaches, particularly transformer-based models, achieve strong performance but require large labeled training datasets and lack interpretability [12]. The winning approach in the CommonLit Readability Prize competition used RoBERTa-large to achieve root mean squared error (RMSE) of 0.464 on the test set [10, 12].

  Against this backdrop, a natural hypothesis emerges from information theory: if readable texts have more predictable patterns (higher redundancy), then lossless compression algorithms should compress them more effectively, yielding a simple training-free readability metric based solely on compression ratio (compressed size / original size). This hypothesis is intuitively appealing because it connects readability to Kolmogorov complexity—the theoretical minimum description length of a string [6]. Readable texts, with their conventional word choices and repeated structures, should have lower Kolmogorov complexity and be more compressible.

  This paper reports the results of systematically evaluating this hypothesis on four standard readability benchmark datasets with 14,629 total examples \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-5444c0-why-compression-ratio-fails-as-a-readabi/tree/main/round-2/experiment-1}}. Contrary to the hypothesis, we find that compression ratios show negligible correlation with human readability judgments on real benchmark data. On the CommonLit test set (473 examples with human ratings), gzip compression achieves Pearson r = −0.068 (p = 0.14, not significant), while traditional formulas achieve correlations of r = −0.56 to −0.59 (p < 0.001). Regression analysis shows that compression ratio explains essentially zero variance in readability scores (R² = 0.005) compared to 36% explained by traditional metrics.

  We further analyze why this hypothesis fails. Compression algorithms (gzip, LZMA, bz2) operate on character-level and byte-level patterns that do not align with the linguistic and cognitive factors determining readability. Readability depends on semantic predictability, syntactic complexity, and discourse coherence—factors that compression algorithms do not capture because they lack linguistic structure. Our negative results clarify an important boundary: while compression effectively captures certain text properties (e.g., author identity, genre, language), it does not capture the specific types of predictability that correlate with human readability judgments.

  ### Summary of Contributions

  1. We provide the first systematic evaluation of compression ratio as a continuous readability score on four standard benchmark datasets (14,629 examples), including the CommonLit test set with human readability ratings .

  2. We report null results: compression ratios show negligible correlation with readability scores (CommonLit gzip: r = −0.068, p = 0.14), while traditional formulas achieve strong correlations (SMOG: r = −0.586, p < 0.001).

  3. We analyze why the compression-readability hypothesis fails, identifying the mismatch between character-level compression patterns and the linguistic factors that determine readability.

  4. We provide regression analysis with bootstrap confidence intervals and multicollinearity diagnostics, establishing that compression adds no predictive value beyond traditional surface features .

  5. We release standardized datasets and code to facilitate reproducibility and further research on information-theoretic approaches to readability \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-5444c0-why-compression-ratio-fails-as-a-readabi/tree/main/round-1/dataset-1}}.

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

  This implementation is training-free and requires no parameters beyond the choice of compression algorithm \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-5444c0-why-compression-ratio-fails-as-a-readabi/tree/main/round-1/experiment-1}}.

  ### 3.2 Traditional Readability Formulas

  For comparison, we compute five traditional readability metrics using the textstat library [15, 16]:

  1. **Flesch Reading Ease** (FRE) [1]
  2. **Flesch-Kincaid Grade Level** (FKGL) [1]
  3. **SMOG Index** [2]
  4. **Automated Readability Index** (ARI) [3]
  5. **Coleman-Liau Index** (CLI) [4]

  ### 3.3 Datasets

  We evaluate on four benchmark datasets totaling 14,629 examples :

  1. **CommonLit test set** (473 examples): Text excerpts with human readability ratings from the CommonLit Readability Prize competition [10]. Target scores are continuous values where lower scores indicate higher readability.

  2. **OneStopEnglish** (567 examples): Texts at three reading levels (elementary, intermediate, advanced) from Vajjala & Lučić [17].

  3. **agentlans/readability** (13,095 examples): Grade-level scores derived from FineWeb-Edu and TinyStories datasets. Note: the target scores are derived from traditional readability formulas, making this dataset unsuitable for evaluating those same formulas .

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

  The agentlans dataset contains texts from two sources: arXiv papers (4,396 examples) and FineWeb-Edu (2,963 examples). Compression shows moderate negative correlation with grade level for arXiv texts (r = −0.377, 95% CI: [−0.411, −0.339]) but weak correlation for FineWeb-Edu texts (r = −0.153, 95% CI: [−0.186, −0.116]) .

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
summary: >-
  This paper reports null results from systematically evaluating compression ratio as a continuous readability score on four
  benchmark datasets (14,629 examples). Compression ratios show negligible correlation with human readability judgments (CommonLit
  gzip: r=-0.068, p=0.14), while traditional formulas achieve strong correlations (SMOG: r=-0.586, p<0.001). The paper analyzes
  why the hypothesis fails: standard compression algorithms capture character-level redundancy that does not align with linguistic
  factors determining readability. These negative results clarify important boundaries for information-theoretic approaches
  to readability assessment.
</paper_text>

<available_figures>
--- Item 1 ---
id: fig1
title: Dataset Overview
caption: >-
  Overview of the four benchmark datasets used in the evaluation. The CommonLit test set (473 examples) contains human readability
  ratings and is the primary evaluation benchmark. OneStopEnglish (567 examples) has three reading levels. The agentlans dataset
  (13,095 examples) has grade-level scores but these are derived from traditional formulas, making it unsuitable for evaluating
  those same formulas. Wikilarge (494 examples) contains paired complex and simplified texts.
image_gen_detailed_description: >-
  Four horizontal bars showing dataset sizes. Y-axis: dataset names (CommonLit test set, OneStopEnglish, agentlans/readability,
  Wikilarge) in bold text. X-axis: number of examples (linear scale, 0 to 14000). Bar values: CommonLit=473 (blue), OneStopEnglish=567
  (green), agentlans=13095 (orange, with asterisk and note 'target scores derived from formulas'), Wikilarge=494 (red). Below
  each bar, text showing key characteristic: CommonLit shows 'human ratings', agentlans shows '* not suitable for formula
  evaluation' in smaller italic text. Sans-serif font, white background, clean horizontal grid lines, bar labels at end of
  each bar showing exact count.
aspect_ratio: '21:9'
summary: >-
  Shows the four benchmark datasets used in the evaluation with their sizes and characteristics
figure_path: figures/fig1_v0.jpg

--- Item 2 ---
id: fig2
title: 'Correlation Results: Compression vs Traditional Formulas'
caption: >-
  Scatter plots showing the relationship between readability metrics and human readability scores on the CommonLit test set
  (n=473). Compression ratios (top row: gzip, LZMA, bz2) show no visible correlation with readability scores, while traditional
  formulas (bottom row: FRE, FKGL, SMOG) show clear negative correlation. Each point represents one text excerpt. The SMOG
  Index achieves Pearson r = -0.586 (p < 0.001), while gzip achieves r = -0.068 (p = 0.14, not significant). The 95% bootstrap
  confidence intervals are shown as shaded bands around the regression lines.
image_gen_detailed_description: >-
  2x3 grid of scatter plots arranged in two rows. Top row (compression): three scatter plots for gzip, LZMA, bz2 vs CommonLit
  readability score (Y-axis: -3 to +3). X-axis: compression ratio (0.45 to 0.65). Points are light blue circles, semi-transparent.
  Each plot shows a horizontal trend (no correlation). Plot titles: 'gzip (r=-0.068, p=0.14, n.s.)', 'LZMA (r=-0.009, p=0.85,
  n.s.)', 'bz2 (r=-0.020, p=0.66, n.s.)'. Bottom row (traditional): three scatter plots for FRE, FKGL, SMOG vs CommonLit readability
  score. Y-axis: -3 to +3. X-axis: formula values (FRE: 0-100, FKGL: 0-15, SMOG: 5-15). Points are light green circles, semi-transparent.
  Each plot shows clear downward trend. Plot titles: 'FRE (r=-0.560, p<0.001)', 'FKGL (r=-0.540, p<0.001)', 'SMOG (r=-0.586,
  p<0.001)'. Each plot has a regression line in red with shaded 95% CI band. Sans-serif font, white background, consistent
  axis ranges within rows.
aspect_ratio: '21:9'
summary: >-
  Shows scatter plots demonstrating the null correlation for compression vs strong correlation for traditional formulas on
  CommonLit
figure_path: figures/fig2_v0.jpg

--- Item 3 ---
id: fig3
title: 'Why Compression Fails: Mismatch Analysis'
caption: >-
  Conceptual diagram illustrating why compression ratio fails as a readability metric. Compression algorithms (gzip, LZMA,
  bz2) operate on character-level and byte-level patterns (repeated n-grams, frequent symbols), while human readability depends
  on linguistic factors (lexical complexity, syntactic structure, semantic predictability, discourse coherence). The mismatch
  between what compression captures and what readability measures explains the null results.
image_gen_detailed_description: >-
  Two-column conceptual diagram side by side. Left column title in bold: 'What Compression Captures' with light blue background
  header. Three bullet points with simple icons: (1) Repeated character n-grams (icon: 'the the the' in monospace font), (2)
  Frequent symbols (icon: bar chart showing frequency), (3) Byte-level regularities (icon: binary 0101 pattern). Right column
  title in bold: 'What Readability Depends On' with light green background header. Four bullet points with icons: (1) Lexical
  complexity (icon: dictionary emoji or book), (2) Syntactic structure (icon: tree diagram), (3) Semantic predictability (icon:
  brain), (4) Discourse coherence (icon: connected nodes graph). Center: large red X mark (300px) with text 'MISMATCH' above
  it. Bottom: text box with border saying 'Compression lacks linguistic structure -> cannot predict readability'. Arrows from
  left column pointing to center X, arrows from right column pointing to center X. Sans-serif font, white background, clean
  professional layout.
aspect_ratio: '21:9'
summary: >-
  Conceptual diagram explaining the mismatch between compression patterns and readability factors
figure_path: figures/fig3_v0.jpg
</available_figures>

<figure_requirements>
CRITICAL: Include ALL figures from <available_figures>. No exceptions.

- Every figure MUST use \includegraphics{figures/filename.jpg}
- Do NOT skip, convert to tables, or describe without inserting
- Each needs: \begin{figure*|figure}[placement], \includegraphics, \caption, \label, \end{...} — pick env + placement by the figure's `aspect_ratio` field (see PLACEMENT below). Constrain every \includegraphics with `width=\linewidth,height=0.4\textheight,keepaspectratio` (single-column) or `width=\textwidth,height=0.45\textheight,keepaspectratio` (figure*). Use exactly these option keys — `max height=` is NOT valid LaTeX
- Use the `caption` field from each figure for \caption{...} — do NOT invent new captions
- Place figures where their [FIGURE:fig_id] markers appear in paper_text
- VERIFICATION: paper.tex MUST have exact same number of \includegraphics as <available_figures>
- Do NOT generate new figure images (no matplotlib, no PIL, no image generation). Use ONLY the pre-generated figures from <available_figures>. They were already created by a previous pipeline step.

PLACEMENT BY ASPECT RATIO (use the `aspect_ratio` field on each figure):
- `21:9` (architecture diagrams / hero figures): \begin{figure*}[!t] (full two-column width, top of page). The hero architecture diagram should appear EARLY in the paper — typically at the top of page 2. Marker placement in paper_text already determines this; preserve it.
- `16:9` (comparisons, multi-panel results): \begin{figure*}[!t] for full-width or \begin{figure}[!htbp] for single-column.
- `4:3` / `1:1` / `3:2` / `3:4` / `9:16`: \begin{figure}[!htbp] (single-column).
</figure_requirements>

<artifact_links>
The paper_text contains \footnote{Code: \url{...}} references linking to artifact source code
on GitHub. Include \usepackage{hyperref} and \usepackage{url}.
Preserve these exactly as-is — do not remove, rewrite, or convert them to plain text.
The URLs will not resolve yet (the repo is deployed after compilation) — do NOT try to verify or fix them.
</artifact_links>

<headings>
NEVER use inline math (``$...$``) inside ``\section{...}`` / ``\subsection{...}`` / ``\subsubsection{...}`` arguments — hyperref's bookmark builder errors out (``Token not allowed in a PDF string``) and the PDF outline breaks. If a section heading needs a math-looking term, use the text equivalent (``d star`` not ``$d^*$``, ``alpha-equivalent`` not ``$\alpha$-equivalent``) or wrap it in ``\texorpdfstring{$math$}{plain}``. Inline math inside body paragraphs is fine.
</headings>

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Read and STRICTLY follow these skills: aii-paper-to-latex, aii-semscholar-bib.
TODO 2. Review <paper_text> and <available_figures>. Copy all figure images into ./figures/ in your workspace. Count figures — MUST include every one. Plan placements per section. Build `./references.bib` via aii_semscholar_bib__fetch — collect DOIs/ArXiv IDs from <paper_text> and batch-fetch all BibTeX in one call. Do NOT fabricate entries.
TODO 3. Create `./paper.tex` per aii-paper-to-latex skill's setup, write ALL sections, insert ALL figures from <available_figures>, include `./references.bib` via \bibliography. Compile to PDF per skill's process. Fix errors.
TODO 4. CRITICAL VERIFICATION: Run `grep -c 'includegraphics' paper.tex`, confirm count equals figures in <available_figures>. If not, add missing figures. Verify `./paper.pdf` was created.
TODO 5. VISUAL REVIEW: Write Python script to convert EVERY page of paper.pdf to PNG at 150 DPI (use pdf2image or pymupdf). Then read ALL page screenshots — each page image costs ~1,600 tokens so a 15-page paper is only ~24K tokens. You MUST read every page. The ONLY exception is if all page images would not fit in your remaining context — in that case, read as many as fit and state which pages you are skipping and why. Check every page for layout issues, overlapping figures, cut-off text, bad spacing, formatting problems. Fix issues and recompile.
TODO 6. FINAL READ: Check page count (`pdfinfo paper.pdf` or pymupdf). Read entire paper.pdf — check for missing sections, unclear explanations, inconsistencies, typos. Fix and recompile. The ONLY exception is if all pages would not fit in your remaining context — in that case, read as many pages as fit and state which pages you are skipping and why.
</todos>

---

Output the result as JSON to: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "FullPaperExpectedFiles": {
      "description": "All expected output files from full paper generation.",
      "properties": {
        "paper_tex_path": {
          "description": "Path to LaTeX source file. Example: 'paper.tex'",
          "title": "Paper Tex Path",
          "type": "string"
        },
        "paper_pdf_path": {
          "description": "Path to compiled PDF. Example: 'paper.pdf'",
          "title": "Paper Pdf Path",
          "type": "string"
        },
        "references_bib_path": {
          "description": "Path to BibTeX bibliography file. Example: 'references.bib'",
          "title": "References Bib Path",
          "type": "string"
        },
        "figure_paths": {
          "description": "Paths to all figure image files. Example: ['figures/fig1_v0.jpg', 'figures/fig2_v0.jpg']",
          "items": {
            "type": "string"
          },
          "title": "Figure Paths",
          "type": "array"
        }
      },
      "required": [
        "paper_tex_path",
        "paper_pdf_path",
        "references_bib_path",
        "figure_paths"
      ],
      "title": "FullPaperExpectedFiles",
      "type": "object"
    }
  },
  "description": "Full paper \u2014 structured output from paper generation.",
  "properties": {
    "title": {
      "description": "Paper title in plain, everyday language \u2014 short and jargon-free so a non-expert grasps it at a glance. Aim for about 4-8 words (~40 characters).",
      "maxLength": 90,
      "minLength": 12,
      "title": "Title",
      "type": "string"
    },
    "summary": {
      "description": "Brief summary of the generated paper: sections written, figures included, compilation status",
      "maxLength": 5000,
      "minLength": 500,
      "title": "Summary",
      "type": "string"
    },
    "out_expected_files": {
      "$ref": "#/$defs/FullPaperExpectedFiles",
      "description": "All output files you created. Must include paper.tex, paper.pdf, references.bib, and paths to all figure files."
    }
  },
  "required": [
    "title",
    "summary",
    "out_expected_files"
  ],
  "title": "FullPaper",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.sdk_openhands_agent_struct_out.json`.
````

### [2] HUMAN-USER prompt · 2026-07-09 04:04:17 UTC

```
Propose a simple, novel ML method for scoring text readability and validate it.
```

### [3] SKILL-INPUT — aii-paper-to-latex · 2026-07-09 04:04:47 UTC

The agent loaded the **aii-paper-to-latex** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-paper-to-latex
description: LaTeX paper assembly and compilation. Covers document setup, figure inclusion from pre-generated JPEGs, compilation process, and output files. Use when assembling a paper from pre-written text and pre-generated figures into a compiled PDF.
---

## LaTeX Paper Assembly

Assembles a research paper from paper text, pre-generated figure JPEGs, and bibliography into a compiled PDF.

### Document Setup

```latex
\documentclass[11pt,letterpaper]{article}
\usepackage{graphicx, geometry, amsmath, hyperref, natbib, booktabs, xcolor, listings}
\geometry{margin=1in}
\hypersetup{colorlinks=true, linkcolor=black, citecolor=black, urlcolor=black}
```

### Figure Inclusion

CRITICAL: Include ALL figures. Every figure MUST appear in the paper.

```latex
\begin{figure}[!htbp]
  \centering
  \includegraphics[width=0.92\textwidth,keepaspectratio]{figures/filename.jpg}
  \caption{Descriptive caption.}
  \label{fig:label}
\end{figure}
```

Rules:
- ALWAYS use `[!htbp]` float placement (NOT `[t]` or `[h]` alone)
- ALWAYS constrain with `width` and `keepaspectratio` to prevent page takeover
- Every figure needs `\caption`, `\label`, and a `\ref` in the text
- Do NOT convert figures to tables or describe them without inserting the image
- Do NOT skip any figures

### Compilation Process

Run each command separately (do NOT chain with `&&` — pdflatex often exits non-zero on warnings, which would skip bibtex and leave citations as `??`):

```bash
pdflatex -interaction=nonstopmode paper.tex
bibtex paper
pdflatex -interaction=nonstopmode paper.tex
pdflatex -interaction=nonstopmode paper.tex
```

All four commands are required. Skipping bibtex causes `??` in all citations.
Fix any errors between runs. Verify `./paper.pdf` was created.

### Output Files

- `./paper.tex` — LaTeX source
- `./references.bib` — bibliography file
- `./paper.pdf` — compiled PDF
- `./figures/*.jpg` — all figure images (pre-generated, copied into workspace)
````

### [4] SKILL-INPUT — aii-semscholar-bib · 2026-07-09 04:04:47 UTC

The agent loaded the **aii-semscholar-bib** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-semscholar-bib
description: Build bibliographies using Semantic Scholar. Batch-fetch BibTeX for papers by DOI, ArXiv ID, or title. Use when writing papers, generating reference lists, or building .bib files.
---

## Tool: `aii_semscholar_bib__fetch`

Batch-fetch BibTeX entries from Semantic Scholar. Pass all references in a single call — the tool handles batching internally.

### How it works

1. **DOI/ArXiv refs** → batched into POST /paper/batch calls (up to 500 per API call, auto-chunked)
2. **Title-only refs** → individual GET /paper/search/match (1s delay between)
3. **Post-process** → fix entry type, fix citation key (AuthorYYYY), inject DOI

The ability server runs a single worker (`max_threads: 1`). Multiple concurrent tool calls are queued — each runs independently (no cross-request aggregation). Batching happens within each request.

### Input format

```json
{
  "references": [
    {"doi": "10.48550/arXiv.1706.03762", "author": "Vaswani", "year": 2017},
    {"arxiv": "2201.11903", "author": "Wei", "year": 2022},
    {"title": "Tree of Thoughts", "author": "Yao", "year": 2023}
  ]
}
```

Each reference object can have:
- `doi` — DOI string (ArXiv DOIs like `10.48550/arXiv.XXXX.XXXXX` auto-convert to ArXiv IDs)
- `arxiv` — ArXiv ID (e.g. `"2305.14325"`)
- `title` — Paper title (used for search/match when no DOI/ArXiv)
- `author` — First author last name (for cleaner citation key)
- `year` — Publication year (int, for citation key)

At least one of `doi`, `arxiv`, or `title` is required per reference.

### Output format

```json
{
  "success": true,
  "bib_text": "@inproceedings{Vaswani2017, ...}\n\n@article{Wei2022, ...}",
  "total": 3,
  "found": 3,
  "failed_count": 0,
  "entries": [{"citation_key": "Vaswani2017", "bibtex": "...", "title": "...", "doi": "...", "arxiv": ""}],
  "failed": []
}
```

### Workflow

1. Collect DOIs, ArXiv IDs, or titles for all papers you need to cite
2. Call `aii_semscholar_bib__fetch` with the full list in **one call**
3. Save `bib_text` from the response to your `references.bib` file
4. Check `failed` — for any missed papers, follow the **fallback procedure** below

### Fallback for failed references (MANDATORY)

NEVER fabricate BibTeX. For each failed reference:
1. **WebSearch** for `"Title" author year` (try `site:arxiv.org` too)
2. **WebFetch** the paper page → extract title, authors, year, venue, DOI/ArXiv ID
3. If DOI/ArXiv found → retry `aii_semscholar_bib__fetch` with it
4. Last resort: write BibTeX by hand using **only verified info from the actual paper page**

---

### CLI (for manual use / debugging)

```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-semscholar-bib" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_semscholar_bib__fetch.py --refs '[
  {"doi": "10.48550/arXiv.1706.03762", "author": "Vaswani", "year": 2017},
  {"arxiv": "2201.11903", "author": "Wei", "year": 2022},
  {"title": "Tree of Thoughts", "author": "Yao", "year": 2023}
]'
```

`--json, -j` — output raw JSON instead of .bib text

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then import the `@aii_ability` function from the script and call it directly — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````

### [5] SYSTEM-USER prompt · 2026-07-09 04:18:33 UTC

````
YOUR PREVIOUS SESSION WAS INTERRUPTED: A single operation exceeded the 720s message timeout. Each individual operation must complete within 720s. Do NOT mock, skip, or compromise your execution — still do the real work. Try to make operations run faster if possible. If a command genuinely takes longer than 720s, split it into sequential parts that each complete within the time limit.

Last messages before interruption:
  - [agent_tool_call] terminal: Tool: terminal
{
  "command": "",
  "is_input": false,
  "timeout": 120.0,
  "reset": false
}
  - [agent_tool_result] terminal: Tool: terminal
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "No previous running command to retrieve logs from."}], "is_error": true, "command": "", "exit_code": null, "timeout": false, "metadata": {"exit_code": -1, "pid": -1, "username": null, "hostname": null, "working_dir"
  - [agent_response]: Let me try a different approach - I'll create the references.bib file manually using verified information from the references in the paper text. This is the fallback procedure mentioned in the skill.
  - [agent_tool_call] file_editor: Tool: file_editor
{
  "command": "create",
  "path": "/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace/references.bib",
  "file_text": "@article{Flesch1948,\n  title={A new readability yardstick},\n  author={Flesch, Rudolf},\n  journal={Journ
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "File created successfully at: /ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace/references.bib"}], "is_error": false, "command": "create", "path": "/ai-inv
  - [agent_think]: Now I've created the references.bib file. Let me update the task tracker and move on to creating the paper.tex file. I need to:

1. Create paper.tex following the aii-paper-to-latex skill guidelines
2. Include all sections from the paper_text
3. Insert all 3 figures from available_figures at the cor
  - [agent_response]: Now let me update the task tracker and create the paper.tex file.
  - [agent_tool_call] task_tracker: Tool: task_tracker
{
  "command": "plan",
  "task_list": [
    {
      "title": "Read and STRICTLY follow these skills: aii-paper-to-latex, aii-semscholar-bib.",
      "notes": "",
      "status": "done"
    },
    {
      "title": "Review <paper_text> and <available_figures>. Copy all figure images
  - [agent_tool_result] task_tracker: Tool: task_tracker
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "Task list has been updated with 6 item(s)."}], "is_error": false, "command": "plan", "task_list": [{"title": "Read and STRICTLY follow these skills: aii-paper-to-latex, aii-semscholar-bib.", "notes": "", "status
  - [agent_response]: Now let me create the paper.tex file. I'll follow the aii-paper-to-latex skill guidelines carefully. The paper uses the two-column format and includes all figures with proper placement.
  - [agent_tool_call] file_editor: Tool: file_editor
{
  "command": "create",
  "path": "/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex",
  "file_text": "\\documentclass[11pt,letterpaper]{article}\n\\usepackage{graphicx, geometry, amsmath, hyperref, natbib, booktab
  - [agent_tool_result] file_editor: Tool: file_editor
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "File created successfully at: /ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.tex"}], "is_error": false, "command": "create", "path": "/ai-inventor
  - [agent_response]: Now let me compile the LaTeX paper to PDF. I'll follow the aii-paper-to-latex skill's compilation process.
  - [agent_tool_call] terminal: Tool: terminal
{
  "command": "cd /ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace && pdflatex -interaction=nonstopmode paper.tex 2>&1 | tail -50",
  "is_input": false,
  "timeout": 60.0,
  "reset": false
}
  - [agent_tool_result] terminal: Tool: terminal
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "bash: pdflatex: command not found"}], "is_error": false, "command": "cd /ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace && pdflatex -interaction=nonstopmode
  - [agent_response]: Let me check what LaTeX tools are available in the system.
  - [agent_tool_call] terminal: Tool: terminal
{
  "command": "which latex pdflatex xelatex lualatex 2>/dev/null || echo \"No LaTeX found in PATH\"",
  "is_input": false,
  "timeout": null,
  "reset": false
}
  - [agent_tool_result] terminal: Tool: terminal
Result:
{"content": [{"cache_prompt": false, "type": "text", "text": "No LaTeX found in PATH"}], "is_error": false, "command": "which latex pdflatex xelatex lualatex 2>/dev/null || echo \"No LaTeX found in PATH\"", "exit_code": 0, "timeout": false, "metadata": {"exit_code": 0, "pid": 
  - [agent_response]: LaTeX is not installed. Let me install it using apt-get or check if there's a way to install it.
  - [agent_tool_call] terminal: Tool: terminal
{
  "command": "apt-get update && apt-get install -y texlive-latex-base texlive-latex-extra texlive-fonts-recommended 2>&1 | tail -20",
  "is_input": false,
  "timeout": 300.0,
  "reset": false
}

CONTINUE FOLLOWING THESE INSTRUCTIONS:

<workspace>
Your workspace: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace/`:
GOOD: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace/file.py`, `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>

<task>
Create a publication-ready top-conference LaTeX paper with BibTeX from <paper_text> and <available_figures>, compile to PDF.
</task>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<paper_text>
title: >-
  Why Compression Ratio Fails as a Readability Metric: A Systematic Evaluation on Benchmark Datasets
abstract: >-
  Text readability assessment traditionally relies on surface-level formulas (Flesch-Kincaid, SMOG) or supervised machine
  learning models requiring large training datasets. A compelling alternative would be a training-free metric based on information
  theory: using text compression ratio (compressed size / original size) as a continuous readability score, grounded in the
  intuition that readable texts have higher redundancy and are therefore more compressible. This paper presents the first
  systematic evaluation of this hypothesis on four standard readability benchmark datasets totaling 14,629 examples, including
  the CommonLit test set with human readability ratings. Results show that compression ratios achieve negligible correlations
  with readability scores: gzip compression achieves Pearson r = -0.068 (p = 0.14, not significant) on CommonLit, while traditional
  readability formulas achieve strong correlations (SMOG: r = -0.586, p < 0.001). Regression analysis confirms compression
  adds no predictive value beyond traditional metrics (R² = 0.005 vs. 0.360). We analyze why the hypothesis fails: compression
  algorithms capture character-level and word-level redundancy that does not align with the cognitive and linguistic factors
  that determine human readability judgments. Our findings demonstrate that Kolmogorov complexity approximations via standard
  compression do not capture the specific types of predictability that make texts readable, providing important negative evidence
  that clarifies the limitations of information-theoretic approaches to readability assessment.
paper_text: |
  # Why Compression Ratio Fails as a Readability Metric: A Systematic Evaluation on Benchmark Datasets

  ## Abstract

  Text readability assessment traditionally relies on surface-level formulas (Flesch-Kincaid, SMOG) or supervised machine learning models requiring large training datasets. A compelling alternative would be a training-free metric based on information theory: using text compression ratio (compressed size / original size) as a continuous readability score, grounded in the intuition that readable texts have higher redundancy and are therefore more compressible. This paper presents the first systematic evaluation of this hypothesis on four standard readability benchmark datasets totaling 14,629 examples, including the CommonLit test set with human readability ratings. Results show that compression ratios achieve negligible correlations with readability scores: gzip compression achieves Pearson r = -0.068 (p = 0.14, not significant) on CommonLit, while traditional readability formulas achieve strong correlations (SMOG: r = -0.586, p < 0.001). Regression analysis confirms compression adds no predictive value beyond traditional metrics (R² = 0.005 vs. 0.360). We analyze why the hypothesis fails: compression algorithms capture character-level and word-level redundancy that does not align with the cognitive and linguistic factors that determine human readability judgments. Our findings demonstrate that Kolmogorov complexity approximations via standard compression do not capture the specific types of predictability that make texts readable, providing important negative evidence that clarifies the limitations of information-theoretic approaches to readability assessment.

  **Keywords:** readability assessment, text compression, information theory, negative results, benchmark evaluation

  ## 1. Introduction

  Readability assessment—determining how easy or difficult a text is to read—is a fundamental task in natural language processing with applications in education, content creation, accessibility technology, and document simplification. Teachers match texts to students' reading levels; publishers adapt content for target audiences; and accessibility tools modify content for readers with diverse abilities. Despite decades of research, existing readability assessment methods have significant limitations that prevent universal adoption.

  Traditional readability formulas, developed since the 1940s, rely on superficial surface features: word length, sentence length, and syllable counts [1, 2]. The Flesch Reading Ease formula computes a score based on average sentence length and average word length (syllables per word) [1]. The SMOG Index counts polysyllabic words to estimate grade level [2]. While these formulas are simple to compute and interpret, they ignore semantic complexity, syntactic structure, and discourse coherence. Recent work shows traditional formulas have correlations of approximately r = 0.52–0.58 with human judgments on the CLEAR corpus [11], leaving substantial variance unexplained.

  Machine learning approaches, particularly transformer-based models, achieve strong performance but require large labeled training datasets and lack interpretability [12]. The winning approach in the CommonLit Readability Prize competition used RoBERTa-large to achieve root mean squared error (RMSE) of 0.464 on the test set [10, 12].

  Against this backdrop, a natural hypothesis emerges from information theory: if readable texts have more predictable patterns (higher redundancy), then lossless compression algorithms should compress them more effectively, yielding a simple training-free readability metric based solely on compression ratio (compressed size / original size). This hypothesis is intuitively appealing because it connects readability to Kolmogorov complexity—the theoretical minimum description length of a string [6]. Readable texts, with their conventional word choices and repeated structures, should have lower Kolmogorov complexity and be more compressible.

  This paper reports the results of systematically evaluating this hypothesis on four standard readability benchmark datasets with 14,629 total examples \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-5444c0-why-compression-ratio-fails-as-a-readabi/tree/main/round-2/experiment-1}}. Contrary to the hypothesis, we find that compression ratios show negligible correlation with human readability judgments on real benchmark data. On the CommonLit test set (473 examples with human ratings), gzip compression achieves Pearson r = −0.068 (p = 0.14, not significant), while traditional formulas achieve correlations of r = −0.56 to −0.59 (p < 0.001). Regression analysis shows that compression ratio explains essentially zero variance in readability scores (R² = 0.005) compared to 36% explained by traditional metrics.

  We further analyze why this hypothesis fails. Compression algorithms (gzip, LZMA, bz2) operate on character-level and byte-level patterns that do not align with the linguistic and cognitive factors determining readability. Readability depends on semantic predictability, syntactic complexity, and discourse coherence—factors that compression algorithms do not capture because they lack linguistic structure. Our negative results clarify an important boundary: while compression effectively captures certain text properties (e.g., author identity, genre, language), it does not capture the specific types of predictability that correlate with human readability judgments.

  ### Summary of Contributions

  1. We provide the first systematic evaluation of compression ratio as a continuous readability score on four standard benchmark datasets (14,629 examples), including the CommonLit test set with human readability ratings .

  2. We report null results: compression ratios show negligible correlation with readability scores (CommonLit gzip: r = −0.068, p = 0.14), while traditional formulas achieve strong correlations (SMOG: r = −0.586, p < 0.001).

  3. We analyze why the compression-readability hypothesis fails, identifying the mismatch between character-level compression patterns and the linguistic factors that determine readability.

  4. We provide regression analysis with bootstrap confidence intervals and multicollinearity diagnostics, establishing that compression adds no predictive value beyond traditional surface features .

  5. We release standardized datasets and code to facilitate reproducibility and further research on information-theoretic approaches to readability \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-5444c0-why-compression-ratio-fails-as-a-readabi/tree/main/round-1/dataset-1}}.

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

  This implementation is training-free and requires no parameters beyond the choice of compression algorithm \footnote{Code: \url{https://github.com/AMGrobelnik/ai-invention-5444c0-why-compression-ratio-fails-as-a-readabi/tree/main/round-1/experiment-1}}.

  ### 3.2 Traditional Readability Formulas

  For comparison, we compute five traditional readability metrics using the textstat library [15, 16]:

  1. **Flesch Reading Ease** (FRE) [1]
  2. **Flesch-Kincaid Grade Level** (FKGL) [1]
  3. **SMOG Index** [2]
  4. **Automated Readability Index** (ARI) [3]
  5. **Coleman-Liau Index** (CLI) [4]

  ### 3.3 Datasets

  We evaluate on four benchmark datasets totaling 14,629 examples :

  1. **CommonLit test set** (473 examples): Text excerpts with human readability ratings from the CommonLit Readability Prize competition [10]. Target scores are continuous values where lower scores indicate higher readability.

  2. **OneStopEnglish** (567 examples): Texts at three reading levels (elementary, intermediate, advanced) from Vajjala & Lučić [17].

  3. **agentlans/readability** (13,095 examples): Grade-level scores derived from FineWeb-Edu and TinyStories datasets. Note: the target scores are derived from traditional readability formulas, making this dataset unsuitable for evaluating those same formulas .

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

  The agentlans dataset contains texts from two sources: arXiv papers (4,396 examples) and FineWeb-Edu (2,963 examples). Compression shows moderate negative correlation with grade level for arXiv texts (r = −0.377, 95% CI: [−0.411, −0.339]) but weak correlation for FineWeb-Edu texts (r = −0.153, 95% CI: [−0.186, −0.116]) .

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
summary: >-
  This paper reports null results from systematically evaluating compression ratio as a continuous readability score on four
  benchmark datasets (14,629 examples). Compression ratios show negligible correlation with human readability judgments (CommonLit
  gzip: r=-0.068, p=0.14), while traditional formulas achieve strong correlations (SMOG: r=-0.586, p<0.001). The paper analyzes
  why the hypothesis fails: standard compression algorithms capture character-level redundancy that does not align with linguistic
  factors determining readability. These negative results clarify important boundaries for information-theoretic approaches
  to readability assessment.
</paper_text>

<available_figures>
--- Item 1 ---
id: fig1
title: Dataset Overview
caption: >-
  Overview of the four benchmark datasets used in the evaluation. The CommonLit test set (473 examples) contains human readability
  ratings and is the primary evaluation benchmark. OneStopEnglish (567 examples) has three reading levels. The agentlans dataset
  (13,095 examples) has grade-level scores but these are derived from traditional formulas, making it unsuitable for evaluating
  those same formulas. Wikilarge (494 examples) contains paired complex and simplified texts.
image_gen_detailed_description: >-
  Four horizontal bars showing dataset sizes. Y-axis: dataset names (CommonLit test set, OneStopEnglish, agentlans/readability,
  Wikilarge) in bold text. X-axis: number of examples (linear scale, 0 to 14000). Bar values: CommonLit=473 (blue), OneStopEnglish=567
  (green), agentlans=13095 (orange, with asterisk and note 'target scores derived from formulas'), Wikilarge=494 (red). Below
  each bar, text showing key characteristic: CommonLit shows 'human ratings', agentlans shows '* not suitable for formula
  evaluation' in smaller italic text. Sans-serif font, white background, clean horizontal grid lines, bar labels at end of
  each bar showing exact count.
aspect_ratio: '21:9'
summary: >-
  Shows the four benchmark datasets used in the evaluation with their sizes and characteristics
figure_path: figures/fig1_v0.jpg

--- Item 2 ---
id: fig2
title: 'Correlation Results: Compression vs Traditional Formulas'
caption: >-
  Scatter plots showing the relationship between readability metrics and human readability scores on the CommonLit test set
  (n=473). Compression ratios (top row: gzip, LZMA, bz2) show no visible correlation with readability scores, while traditional
  formulas (bottom row: FRE, FKGL, SMOG) show clear negative correlation. Each point represents one text excerpt. The SMOG
  Index achieves Pearson r = -0.586 (p < 0.001), while gzip achieves r = -0.068 (p = 0.14, not significant). The 95% bootstrap
  confidence intervals are shown as shaded bands around the regression lines.
image_gen_detailed_description: >-
  2x3 grid of scatter plots arranged in two rows. Top row (compression): three scatter plots for gzip, LZMA, bz2 vs CommonLit
  readability score (Y-axis: -3 to +3). X-axis: compression ratio (0.45 to 0.65). Points are light blue circles, semi-transparent.
  Each plot shows a horizontal trend (no correlation). Plot titles: 'gzip (r=-0.068, p=0.14, n.s.)', 'LZMA (r=-0.009, p=0.85,
  n.s.)', 'bz2 (r=-0.020, p=0.66, n.s.)'. Bottom row (traditional): three scatter plots for FRE, FKGL, SMOG vs CommonLit readability
  score. Y-axis: -3 to +3. X-axis: formula values (FRE: 0-100, FKGL: 0-15, SMOG: 5-15). Points are light green circles, semi-transparent.
  Each plot shows clear downward trend. Plot titles: 'FRE (r=-0.560, p<0.001)', 'FKGL (r=-0.540, p<0.001)', 'SMOG (r=-0.586,
  p<0.001)'. Each plot has a regression line in red with shaded 95% CI band. Sans-serif font, white background, consistent
  axis ranges within rows.
aspect_ratio: '21:9'
summary: >-
  Shows scatter plots demonstrating the null correlation for compression vs strong correlation for traditional formulas on
  CommonLit
figure_path: figures/fig2_v0.jpg

--- Item 3 ---
id: fig3
title: 'Why Compression Fails: Mismatch Analysis'
caption: >-
  Conceptual diagram illustrating why compression ratio fails as a readability metric. Compression algorithms (gzip, LZMA,
  bz2) operate on character-level and byte-level patterns (repeated n-grams, frequent symbols), while human readability depends
  on linguistic factors (lexical complexity, syntactic structure, semantic predictability, discourse coherence). The mismatch
  between what compression captures and what readability measures explains the null results.
image_gen_detailed_description: >-
  Two-column conceptual diagram side by side. Left column title in bold: 'What Compression Captures' with light blue background
  header. Three bullet points with simple icons: (1) Repeated character n-grams (icon: 'the the the' in monospace font), (2)
  Frequent symbols (icon: bar chart showing frequency), (3) Byte-level regularities (icon: binary 0101 pattern). Right column
  title in bold: 'What Readability Depends On' with light green background header. Four bullet points with icons: (1) Lexical
  complexity (icon: dictionary emoji or book), (2) Syntactic structure (icon: tree diagram), (3) Semantic predictability (icon:
  brain), (4) Discourse coherence (icon: connected nodes graph). Center: large red X mark (300px) with text 'MISMATCH' above
  it. Bottom: text box with border saying 'Compression lacks linguistic structure -> cannot predict readability'. Arrows from
  left column pointing to center X, arrows from right column pointing to center X. Sans-serif font, white background, clean
  professional layout.
aspect_ratio: '21:9'
summary: >-
  Conceptual diagram explaining the mismatch between compression patterns and readability factors
figure_path: figures/fig3_v0.jpg
</available_figures>

<figure_requirements>
CRITICAL: Include ALL figures from <available_figures>. No exceptions.

- Every figure MUST use \includegraphics{figures/filename.jpg}
- Do NOT skip, convert to tables, or describe without inserting
- Each needs: \begin{figure*|figure}[placement], \includegraphics, \caption, \label, \end{...} — pick env + placement by the figure's `aspect_ratio` field (see PLACEMENT below). Constrain every \includegraphics with `width=\linewidth,height=0.4\textheight,keepaspectratio` (single-column) or `width=\textwidth,height=0.45\textheight,keepaspectratio` (figure*). Use exactly these option keys — `max height=` is NOT valid LaTeX
- Use the `caption` field from each figure for \caption{...} — do NOT invent new captions
- Place figures where their [FIGURE:fig_id] markers appear in paper_text
- VERIFICATION: paper.tex MUST have exact same number of \includegraphics as <available_figures>
- Do NOT generate new figure images (no matplotlib, no PIL, no image generation). Use ONLY the pre-generated figures from <available_figures>. They were already created by a previous pipeline step.

PLACEMENT BY ASPECT RATIO (use the `aspect_ratio` field on each figure):
- `21:9` (architecture diagrams / hero figures): \begin{figure*}[!t] (full two-column width, top of page). The hero architecture diagram should appear EARLY in the paper — typically at the top of page 2. Marker placement in paper_text already determines this; preserve it.
- `16:9` (comparisons, multi-panel results): \begin{figure*}[!t] for full-width or \begin{figure}[!htbp] for single-column.
- `4:3` / `1:1` / `3:2` / `3:4` / `9:16`: \begin{figure}[!htbp] (single-column).
</figure_requirements>

<artifact_links>
The paper_text contains \footnote{Code: \url{...}} references linking to artifact source code
on GitHub. Include \usepackage{hyperref} and \usepackage{url}.
Preserve these exactly as-is — do not remove, rewrite, or convert them to plain text.
The URLs will not resolve yet (the repo is deployed after compilation) — do NOT try to verify or fix them.
</artifact_links>

<headings>
NEVER use inline math (``$...$``) inside ``\section{...}`` / ``\subsection{...}`` / ``\subsubsection{...}`` arguments — hyperref's bookmark builder errors out (``Token not allowed in a PDF string``) and the PDF outline breaks. If a section heading needs a math-looking term, use the text equivalent (``d star`` not ``$d^*$``, ``alpha-equivalent`` not ``$\alpha$-equivalent``) or wrap it in ``\texorpdfstring{$math$}{plain}``. Inline math inside body paragraphs is fine.
</headings>

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Read and STRICTLY follow these skills: aii-paper-to-latex, aii-semscholar-bib.
TODO 2. Review <paper_text> and <available_figures>. Copy all figure images into ./figures/ in your workspace. Count figures — MUST include every one. Plan placements per section. Build `./references.bib` via aii_semscholar_bib__fetch — collect DOIs/ArXiv IDs from <paper_text> and batch-fetch all BibTeX in one call. Do NOT fabricate entries.
TODO 3. Create `./paper.tex` per aii-paper-to-latex skill's setup, write ALL sections, insert ALL figures from <available_figures>, include `./references.bib` via \bibliography. Compile to PDF per skill's process. Fix errors.
TODO 4. CRITICAL VERIFICATION: Run `grep -c 'includegraphics' paper.tex`, confirm count equals figures in <available_figures>. If not, add missing figures. Verify `./paper.pdf` was created.
TODO 5. VISUAL REVIEW: Write Python script to convert EVERY page of paper.pdf to PNG at 150 DPI (use pdf2image or pymupdf). Then read ALL page screenshots — each page image costs ~1,600 tokens so a 15-page paper is only ~24K tokens. You MUST read every page. The ONLY exception is if all page images would not fit in your remaining context — in that case, read as many as fit and state which pages you are skipping and why. Check every page for layout issues, overlapping figures, cut-off text, bad spacing, formatting problems. Fix issues and recompile.
TODO 6. FINAL READ: Check page count (`pdfinfo paper.pdf` or pymupdf). Read entire paper.pdf — check for missing sections, unclear explanations, inconsistencies, typos. Fix and recompile. The ONLY exception is if all pages would not fit in your remaining context — in that case, read as many pages as fit and state which pages you are skipping and why.
</todos>

---

Output the result as JSON to: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "FullPaperExpectedFiles": {
      "description": "All expected output files from full paper generation.",
      "properties": {
        "paper_tex_path": {
          "description": "Path to LaTeX source file. Example: 'paper.tex'",
          "title": "Paper Tex Path",
          "type": "string"
        },
        "paper_pdf_path": {
          "description": "Path to compiled PDF. Example: 'paper.pdf'",
          "title": "Paper Pdf Path",
          "type": "string"
        },
        "references_bib_path": {
          "description": "Path to BibTeX bibliography file. Example: 'references.bib'",
          "title": "References Bib Path",
          "type": "string"
        },
        "figure_paths": {
          "description": "Paths to all figure image files. Example: ['figures/fig1_v0.jpg', 'figures/fig2_v0.jpg']",
          "items": {
            "type": "string"
          },
          "title": "Figure Paths",
          "type": "array"
        }
      },
      "required": [
        "paper_tex_path",
        "paper_pdf_path",
        "references_bib_path",
        "figure_paths"
      ],
      "title": "FullPaperExpectedFiles",
      "type": "object"
    }
  },
  "description": "Full paper \u2014 structured output from paper generation.",
  "properties": {
    "title": {
      "description": "Paper title in plain, everyday language \u2014 short and jargon-free so a non-expert grasps it at a glance. Aim for about 4-8 words (~40 characters).",
      "maxLength": 90,
      "minLength": 12,
      "title": "Title",
      "type": "string"
    },
    "summary": {
      "description": "Brief summary of the generated paper: sections written, figures included, compilation status",
      "maxLength": 5000,
      "minLength": 500,
      "title": "Summary",
      "type": "string"
    },
    "out_expected_files": {
      "$ref": "#/$defs/FullPaperExpectedFiles",
      "description": "All output files you created. Must include paper.tex, paper.pdf, references.bib, and paths to all figure files."
    }
  },
  "required": [
    "title",
    "summary",
    "out_expected_files"
  ],
  "title": "FullPaper",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.sdk_openhands_agent_struct_out.json`.

Propose a simple, novel ML method for scoring text readability and validate it.
````
