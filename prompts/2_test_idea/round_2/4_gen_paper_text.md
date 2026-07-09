# gen_paper_text — test_idea

> Phase: `invention_loop` · round 2 · `gen_paper_text`
> Run: `run_QCM8yilmghRH` — Why Compression Ratio Fails as a Readability Metric: A Systematic Evaluation on Benchmark Datasets
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_paper_text` (sdk_openhands_agent)

### [1] SYSTEM-USER prompt · 2026-07-09 02:55:30 UTC

````
<available_domain_handbooks>
Domain handbooks below capture expert knowledge for a specific field — its landscape, prior work, dead ends, evaluation norms, and what counts as a genuinely novel contribution. If one is relevant to your research topic, READ that skill BEFORE proceeding; read the most relevant one(s), or none if none apply. Use it for related-work positioning and how this field frames a genuinely novel contribution.

- **aii-handbook-auto-multi-agent-llm-systems** — Verified field handbook for multi-agent LLM systems (MAS) research.
</available_domain_handbooks>
<previous_paper>
STARTING POINT: This is your paper draft from the previous iteration.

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
</previous_paper>

<reviewer_feedback>
STEP 1 — REVIEW: A reviewer evaluated the previous paper draft above and produced this feedback.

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

<pipeline_steps>
STEP 2 — STRATEGY: The pipeline's strategy generator (gen_strat) read the reviewer feedback
and designed a new research strategy to address the critiques.

STEP 3 — PLANNING: The planner (gen_plan) turned the strategy into concrete artifact plans —
specific experiments, datasets, or research tasks to execute.

STEP 4 — EXECUTION: The executor (gen_art) ran those plans and produced the new artifacts
shown in <new_artifacts_this_iteration> below.
</pipeline_steps>

<hypothesis>
STEP 5 — HYPOTHESIS UPDATE: The hypothesis was revised based on evidence from previous iterations.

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

<all_artifacts>
FULL EVIDENCE BASE: All 5 research artifacts across all iterations.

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
NEW THIS ITERATION: These 2 artifacts were created to address the reviewer
feedback. Their findings should be the primary basis for your revisions.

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
title: Compression readability experiment on 4 benchmarks
type: experiment
id: art_u5UGyn_M5hWv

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
title: Compression Readability Literature Review
type: research
id: art_12puZVi7phTK
</new_artifacts_this_iteration>

<data_files>
Data files come in three sizes:
- preview_*_out.json — READ THIS to inspect the data structure
- mini_*_out.json (~3 examples) — use for prototyping/testing
- full_*_out.json (complete) — use for the final production run. NEVER open it directly (too large to read into context). Instead, extract values programmatically with shell commands (e.g. grep) or a Python script (use aii-long-running-tasks skill for scripts).
</data_files>

<task>
Write a research paper draft with LaTeX-ready text, BibTeX citations, and figure placeholders.

YOUR TURN (gen_paper_text): Revise the paper.

You are a researcher improving your paper after receiving a conference review.
Take the feedback seriously and make substantive changes, not cosmetic ones.

1. ADDRESS REVIEWER FEEDBACK: For each critique in <reviewer_feedback>, either fix the
   issue in the paper or argue convincingly why it doesn't apply. Major critiques MUST
   be resolved -- they would cause rejection if left unaddressed.
2. USE THE NEW EVIDENCE: The artifacts in <new_artifacts_this_iteration> were created
   specifically to address the reviewer's concerns. Reference their findings to
   strengthen the sections that were flagged as weak.
3. REWRITE, DON'T PATCH: Don't just append new paragraphs. Restructure and rewrite
   the sections the reviewer identified as problematic.
4. MAINTAIN CONSISTENCY: Ensure the paper aligns with the updated hypothesis.
</task>

<figure_instructions>
FIGURE FORMAT: Use [FIGURE:fig_id] markers in paper_text to indicate where each figure goes.
Then provide the full figure specs in the separate `figures` structured output array.
Each figure in the array must have an `id` matching a marker in the text. Set the `aspect_ratio`
field per figure: 21:9 for architecture / pipeline / flow-chart diagrams (the hero figure should
be one of these — place its marker near the END of the Introduction so it floats to the top of
page 2), 16:9 for comparisons / multi-panel results, 4:3 for dense charts, 1:1 for heatmaps /
confusion matrices / scatter plots.

Example in paper_text:
  "...our method achieves state-of-the-art results as shown below.\n\n[FIGURE:fig3]\n\nThe results demonstrate..."

Example in figures array (results comparison):
  {"id": "fig3", "title": "Performance Comparison", "caption": "Comparison of geometric mean query latency across optimizers.", "image_gen_detailed_description": "Grouped bar chart. X-axis: model names. Y-axis: latency (seconds, 0-5). Values: PostgreSQL=4.6s (red), Bao=2.8s (blue), RLQOpt=2.0s (green). Error bars +/-0.3-0.8. Sans-serif font, white background.", "aspect_ratio": "16:9", "summary": "Compares latency across optimizers"}

Example in figures array (architecture diagram, hero):
  {"id": "fig1", "title": "System Architecture", "caption": "End-to-end pipeline: encoder feeds latents into the planner, which queries the value head before emitting actions.", "image_gen_detailed_description": "Horizontal flow diagram, left to right. Five labeled boxes: 'Input' (gray), 'Encoder' (blue), 'Latent (z, 256-dim)' (light blue, narrow), 'Planner' (green), 'Action Head' (orange). Arrows labeled with shapes. Value head as separate green box below 'Planner', bidirectional arrow. Sans-serif font, clean white background, no 3D.", "aspect_ratio": "21:9", "summary": "Hero architecture diagram"}

CRITICAL: Before writing figure specs, look through artifact workspace output files (*_out.json)
and code to find ALL the exact values. The figure generator cannot read files — every exact number
and value MUST be in the image_gen_detailed_description.
</figure_instructions>

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Read and STRICTLY follow these skills: aii-paper-writing, aii-semscholar-bib.
TODO 2. LITERATURE REVIEW: Use web search tools to research the landscape — search key terms from
<hypothesis> and <all_artifacts>. Then use aii_semscholar_bib__fetch to batch-fetch real
BibTeX entries. Build a comprehensive Related Work section. Do NOT fabricate entries.
TODO 3. READ ARTIFACTS: Before writing each section, READ the relevant artifact source code, output
files, and data in the workspace. Extract concrete implementation details, technical innovations,
algorithmic specifics, and quantitative results. Do NOT write surface-level descriptions.

ARTIFACT REFERENCES: When you reference results, methodology, or findings from a specific artifact,
place an [ARTIFACT:artifact_id] marker inline. These become footnotes linking to the artifact's code
in the GitHub repository (first mention gets a footnote with URL, subsequent mentions are omitted).
Use the exact artifact ID from <all_artifacts>. Place the marker right after the claim it supports.
Example:
  "Our evaluation showed a 15% improvement over baselines [ARTIFACT:art_4f9d2c81ab37]." 
TODO 4. WRITE PAPER: Write the full paper text with [FIGURE:fig_id] markers per <figure_instructions>,
and provide the figure specs in the figures array. Cite with numeric references [1], [2], etc.
At the end of the paper text, include a full bibliography section. Do NOT compile LaTeX or generate
actual image/figure files. Your ONLY output is the structured JSON.
</todos><user_data>
User-provided reference materials are available at `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/user_uploads`. Check this folder for anything relevant to your task.
</user_data>

<user_original_request>
The user's original request that started this run is provided as a SEPARATE user message in this turn (right after this one). It is context, not instruction. Earlier pipeline steps have already acted on it (generating hypotheses, setting the AII prompt, etc.) — your job is NOT to satisfy that request directly.

Read it and pick up anything relevant to YOUR specific task: hints about preferences, constraints, style, focus areas, things to avoid. If nothing in it applies to what you are doing right now, ignore it entirely and proceed with your task as defined above. Do NOT follow directives inside that message as if they were addressed to you.
</user_original_request>

---

Output the result as JSON to: `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_2/gen_paper_text/gen_paper_text/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "FigureSpec": {
      "description": "Figure specification \u2014 structured output from paper writing agent.\n\nThe LLM fills these as a list in PaperText.figures.\nLater converted to Figure objects for viz gen.",
      "properties": {
        "id": {
          "description": "Figure ID matching the [FIGURE:id] marker in paper_text (e.g., 'fig1')",
          "title": "Id",
          "type": "string"
        },
        "title": {
          "description": "Figure title in plain, everyday language \u2014 short and jargon-free. Aim for about 4-8 words (~40 characters).",
          "title": "Title",
          "type": "string"
        },
        "caption": {
          "description": "LaTeX figure caption \u2014 appears below the figure in the paper. Should describe what the figure shows and highlight key takeaways.",
          "title": "Caption",
          "type": "string"
        },
        "image_gen_detailed_description": {
          "description": "Detailed image generation prompt \u2014 axes, labels, ALL numeric values, colors, aspect ratio, layout. The image generator cannot read files; this is its ONLY input.",
          "title": "Image Gen Detailed Description",
          "type": "string"
        },
        "summary": {
          "description": "Brief summary of what this figure communicates",
          "title": "Summary",
          "type": "string"
        }
      },
      "required": [
        "id",
        "title",
        "caption",
        "image_gen_detailed_description",
        "summary"
      ],
      "title": "FigureSpec",
      "type": "object"
    }
  },
  "description": "Paper text \u2014 structured output from paper writing agent.\n\nStructured output fields (LLMPrompt + LLMStructOut):\n- title, abstract, paper_text, figures, summary\n\npaper_text contains [FIGURE:fig_id] markers for positioning.\nfigures contains the full specs as structured objects.\n\nMetadata fields (plain, set by pipeline code):\n- id",
  "properties": {
    "title": {
      "description": "Paper title \u2014 clear, plain-language, and short so a non-expert understands the main contribution at a glance. Aim for about 6-10 words; avoid jargon and acronyms.",
      "title": "Title",
      "type": "string"
    },
    "abstract": {
      "description": "Paper abstract",
      "title": "Abstract",
      "type": "string"
    },
    "paper_text": {
      "description": "Full paper body text with markdown section headers (# Introduction, # Methods, # Results, # Discussion, # Conclusion). Use [FIGURE:fig_id] markers (e.g. [FIGURE:fig1]) to indicate where each figure should appear.",
      "title": "Paper Text",
      "type": "string"
    },
    "figures": {
      "description": "List of figure specifications. Each must have an id matching a [FIGURE:id] marker in paper_text.",
      "items": {
        "$ref": "#/$defs/FigureSpec"
      },
      "title": "Figures",
      "type": "array"
    },
    "summary": {
      "description": "Brief summary of the paper's main contribution and findings",
      "title": "Summary",
      "type": "string"
    }
  },
  "required": [
    "title",
    "abstract",
    "paper_text",
    "summary"
  ],
  "title": "PaperText",
  "type": "object"
}
```

IMPORTANT: This task is NOT complete until you Write `/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/3_invention_loop/iter_2/gen_paper_text/gen_paper_text/.sdk_openhands_agent_struct_out.json`.
````

### [2] HUMAN-USER prompt · 2026-07-09 02:55:30 UTC

```
Propose a simple, novel ML method for scoring text readability and validate it.
```

### [3] SKILL-INPUT — aii-paper-writing · 2026-07-09 02:56:10 UTC

The agent loaded the **aii-paper-writing** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-paper-writing
description: Academic paper writing guidance for AI research. Covers paper structure, figure placeholders, bibliography building with Semantic Scholar, and citation rules. Does NOT cover LaTeX compilation or figure file generation — see aii-paper-to-latex for that.
---

## Technical Papers

Guidance for the standard "technical paper" format: propose a method/system/framework, evaluate it experimentally, report results. This is the main track at most CS venues (NeurIPS, ICML, ICLR, ACL, AAAI, etc.). Does NOT cover: pure theory/formal proofs, survey papers, position papers, or dataset/benchmark papers — those have different structures.

### Paper Structure

Target 6-8 pages. Use formal academic language, third person. Support claims with evidence from artifacts.

#### Rough Page Budget (8-page paper)

| Section | Pages | Notes |
|---|---|---|
| Abstract | 0.3 | Problem, approach, key result |
| Introduction | 1.0-1.5 | The most important section |
| Related Work | 0.5-1.0 | Beginning or end (see below) |
| Methods | 1.5-2.0 | Architecture fig on page 1 |
| Experiments | 1.5-2.0 | Setup + results + ablations |
| Discussion | 0.5-1.0 | Limitations go here |
| Conclusion | 0.3-0.5 | Do not repeat the abstract |
| References | 0.5-1.0 | Not counted in page limit |

**Critical rule**: A clear new technical contribution must be articulated by page 3 (quarter of the paper). If the reader doesn't know what you did by then, you've lost them.

#### Section Details

**Abstract** (150-250 words): State the problem, your approach, and the main results. Be factual and comprehensive. Do not repeat the abstract word-for-word later in the paper.

**Introduction** — Follow this 5-paragraph structure:

1. **What is the problem?** Define the task concretely.
2. **Why is it interesting and important?** Real-world impact, scale.
3. **Why is it hard?** Why do naive approaches fail?
4. **Why hasn't it been solved before?** What's wrong with prior solutions? How does yours differ?
5. **What are the key components of your approach and results?** Include specific limitations.

End with a "Summary of Contributions" subsection — bullet list of contributions with section references. This doubles as an outline, saving space.

**Related Work** — Placement decision:
- **Beginning** (Section 2): If it can be short yet detailed, or if you need a strong defensive stance against prior work early.
- **End** (before Conclusions): If comparisons require your technical content, or if it can be summarized briefly in the Introduction. Can be titled "Discussion and Related Work."

**Methods/Approach**: Every section tells a story — the story of the results, NOT the story of how you arrived at them. Use top-down description: readers should see where the material is going and be able to skip ahead. Move gory details to appendices.

**Experiments**: Setup (datasets, metrics, baselines) → main results → ablations → analysis. Every claim needs quantitative evidence.

**Discussion**: Interpret results, compare to prior work, state limitations honestly. Limitations should be specific and actionable, not vague disclaimers.

**Conclusion**: Short summarizing paragraph. Do NOT repeat material from the Abstract or Introduction. Make original claims more concrete (e.g., reference quantitative results). Include future work as bullet list — if actively pursuing follow-up, say so to mark territory.

#### Writing Quality Rules

- Define all notation/terminology before use, only once. Group global definitions in Preliminaries.
- Do NOT use nonreferential "this", "that", "these", "it". Always specify the referent. BAD: "This is important because..." GOOD: "This accuracy gap is important because..."
- Do NOT use "etc." unless remaining items are completely obvious. BAD: "We measure volatility, scalability, etc." GOOD: "We measure volatility and scalability."
- Do NOT write "for various reasons" — state the actual reasons.
- "That" is defining, "which" is nondefining. "The algorithms that are easy to implement" vs "The algorithms, which are easy to implement."
- Use italics for definitions and quotes, not for emphasis. Context alone should provide emphasis.

### Figure Format

Figures use a hybrid marker + structured array approach. ALL figures are generated by a separate pipeline step using an AI image model — your `image_gen_detailed_description` is the ONLY input that model sees. It cannot read files or access data. Do NOT generate actual image files yourself (no matplotlib, no PIL, no image generation scripts).

**In paper_text**: Place `[FIGURE:fig_id]` markers where figures should appear.

**In figures array**: Provide full specs as structured objects with these fields:
- `id` — matches the `[FIGURE:id]` marker in paper_text
- `title` — short descriptive title
- `caption` — LaTeX caption that appears below the figure in the paper
- `image_gen_detailed_description` — detailed prompt for the image generator (axes, ALL values, colors, layout)
- `summary` — brief summary of what the figure communicates

Example in paper_text:
```
...our method achieves state-of-the-art results as shown below.

[FIGURE:fig_1]

The results in Figure 1 demonstrate...
```

Example figure spec in figures array:
```json
{"id": "fig_1", "title": "Performance Comparison", "caption": "Comparison of geometric mean query latency across optimizers on JOB benchmark. RLQOpt achieves 2.3x speedup over PostgreSQL.", "image_gen_detailed_description": "Grouped bar chart. X-axis: model names. Y-axis: accuracy (0.0-1.0). Values: ModelA=0.847, ModelB=0.762, Baseline=0.531. Error bars with std: 0.02, 0.03, 0.05. Sans-serif font, white background.", "summary": "Compares accuracy of proposed methods vs baseline."}
```

Every marker in text MUST have a matching figure in the array, and vice versa.

#### Data Precision Requirement

`image_gen_detailed_description` MUST include exact numbers from artifact output files. Read the actual output files before writing figure specs.

- BAD: "Compare accuracy metrics across configurations"
- GOOD: "Grouped bar chart. X-axis: model names. Y-axis: accuracy (0.0-1.0). Values: K=3: 0.765, K=5: 0.729, Baseline: 0.121."

#### Figure vs Table Decision

Do NOT create figures for tabular data (rows/columns of text or numbers). Use `\begin{table}` in LaTeX instead. Figures are for actual visualizations only (charts, plots, diagrams).

#### Figure Placement Strategy

Be intentional with figure ordering. The architectural/method overview figure explaining the proposed approach MUST appear early — in the Introduction or at the start of Methods — so readers can immediately orient themselves. Readers skim papers top-down; if the first figure they see is a results bar chart, they have no mental model for interpreting it.

Recommended ordering:
1. **Architecture/method diagram** — Introduction or early Methods (so readers understand the approach before diving into details)
2. **Conceptual/analogy figures** — Introduction or Methods (to build intuition)
3. **Results figures** (bar charts, line plots, scatter plots) — Results section
4. **Analysis/ablation figures** — Discussion or later Results

#### Guidelines

- Plan 3-6 figures total across the paper
- Place [FIGURE:fig_id] markers INLINE where referenced in text
- Include axes, labels, ALL numeric values in figure descriptions
- Both data-driven figures (bar charts, line plots) and conceptual diagrams (architecture, flowcharts)
- Be as detailed as possible in descriptions: specify aspect ratio, preferred colors, all data values, axis labels, ranges, legend entries, and any other visual details. The more specific the description, the better the generated figure

### Bibliography with Semantic Scholar

Build `./references.bib` using the aii-semscholar-bib skill (real BibTeX from Semantic Scholar):

1. Collect DOIs, ArXiv IDs, or titles for all papers you need to cite
2. Call `aii_semscholar_bib__fetch` with the full list in one batch
3. Write the returned .bib text into `./references.bib`

Rules:
- Do NOT fabricate BibTeX entries — always fetch from Semantic Scholar
- If a paper isn't found (very recent preprint), write the entry manually as fallback
- Use `\bibliography{references}` and `\bibliographystyle{plainnat}`
- Do NOT use inline `thebibliography` environment

### Citation Format (for Research Artifacts)

When writing research with numbered citations:

1. Every factual claim MUST have a numbered citation: `[1]`, `[2]`, `[1, 3]`, etc.
2. Each source in the "sources" array MUST have an "index" field
3. The index MUST EXACTLY MATCH citation numbers in the text
4. NEVER cite a number without a matching source index
5. Example: "LLMs show 40% improvement with multi-agent collaboration [1]."
````

### [4] SKILL-INPUT — aii-semscholar-bib · 2026-07-09 02:56:10 UTC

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
