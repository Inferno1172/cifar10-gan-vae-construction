# CIFAR-10 Part A EDA Unified Notebook Design

## Objective

Redesign `partA_EDA.ipynb` as an EDA-only notebook for ST1504 CA2 Part A. It must retain the author’s established formatting and explanatory voice from `reference.ipynb`, while adding academically rigorous visual analysis that directly informs conditional GAN/VAE modelling, grayscale discussion, augmentation testing, and later generated-image evaluation.

## Notebook identity and writing style

- Reuse the reference identity block: name, class and admin number.
- Format major headings as `### **N. Section**` and subsections as `#### **N.N Subsection**`.
- Separate major sections with the reference pattern `<br>`, horizontal rule, `<br>`.
- Use short markdown cells before code and concise bullet observations after related analyses.
- Keep narrative findings out of Python. Python may contain comments, labels, titles and table column names, but no generated markdown prose.
- Use British spelling and the direct explanatory tone established in `reference.ipynb`.

## Visual system

- Use Seaborn `whitegrid` and the reference palette family: blue `#4C78A8`, orange `#F58518`, green `#54A24B`, with restrained supporting colours.
- Default to wide figures compatible with the reference notebook, commonly 12×4 or 12×5.
- Use single-panel figures for integrity checks and image galleries; use multi-panel figures only when panels answer one shared question.
- Number substantive figures and place a markdown caption immediately below each figure. Captions state what is shown, the sample basis or uncertainty method when applicable, and the modelling relevance.
- Keep the same class-colour mapping across every class-comparative figure.
- Avoid decorative PCA, t-SNE, UMAP, HOG and dominant-colour palette charts.

## Section and analysis structure

### 1. Introduction and EDA objectives

- Introduce CIFAR-10, the 1,000-image/10-class generation task and the EDA role.
- State that the notebook does not preprocess or train models.
- Define how findings will inform class conditioning, normalization, grayscale analysis, augmentation and evaluation.
- Include brief, cited background on CIFAR-10 and frequency artifacts in generated images.

### 2. Dataset loading and integrity

- Load only `tf.keras.datasets.cifar10` and validate shapes, dtypes, label range, pixel range, missing values, constant images and exact duplicates.
- Present split properties in compact tables.
- Show one restrained class-count figure to confirm the official balanced composition.
- End with concrete preparation decisions rather than generic commentary.

### 3. Visual exploration and spatial diversity

- Show a reproducible class atlas with multiple examples per class.
- Show class mean images and spatial variation maps as a single multi-panel figure.
- Replace semantic “typical/atypical” language with “near/far from class prototype”.
- Pair the near/far image strips with class-wise prototype-distance violin distributions, allowing later comparison with generated images for coverage and mode-collapse analysis.

### 4. Class complexity and similarity

- Calculate brightness, contrast, saturation, edge density, colourfulness and pixel diversity in memory-bounded batches.
- Replace the crowded scatter with class centroids and bootstrap 95% confidence intervals for edge density versus colourfulness.
- Add a class-similarity heatmap derived from standardised class-level visual statistics. Label it explicitly as visual-statistic similarity, not semantic similarity.
- Present the centroid plot and similarity heatmap as a two-panel figure with a formal caption.
- Frame easier/harder class rankings as hypotheses to verify after model training.

### 5. Colour and grayscale investigation

- Show identical RGB and grayscale examples.
- Quantify the fraction of visual variation carried by chroma using a clearly defined per-image measure.
- Plot class means with bootstrap 95% confidence intervals.
- Distinguish reduced output dimensionality from lost class/background information.

### 6. Real-image baselines for generated-image evaluation

- Keep the radial frequency baseline and define the computation transparently.
- Show the overall real-image curve with a bootstrap 95% band; retain subtle class profiles only if they remain legible.
- Compare train/test distributions through a compact standardised mean-difference heatmap rather than two generic point plots.
- State exactly how prototype distance, frequency profile and class-level metrics will be reused on generated samples.

### 7. Augmentation suitability

- Show reproducible original/horizontal-flip pairs.
- Explain that semantic preservation is a hypothesis; actual benefit must be tested through a controlled no-augmentation versus flip-augmentation experiment.
- Avoid presenting invariant global metrics as evidence that augmentation improves training.

### 8. EDA conclusions and modelling handoff

- Summarise evidence and downstream decisions in a concise markdown table.
- List pre-registered class-difficulty hypotheses without presenting them as model results.
- Define the three later comparisons: class-wise quality, generated prototype-distance coverage and generated-versus-real frequency profiles.

## Validation and acceptance criteria

- Notebook executes from top to bottom using the project `.venv` and cached CIFAR-10 data.
- All saved code outputs are current and contain no errors.
- All substantive figures have readable labels, non-overlapping legends and markdown captions.
- Bootstrap results are reproducible with seed 1504 and use 1,000 resamples unless runtime requires a documented lower value.
- Every figure supports a rubric item, brief question, preprocessing decision or later evaluation method.
- Narrative remains in markdown cells; code cells contain analysis only.
- HTML export succeeds and preserves the layout.
- `reference.ipynb` remains unchanged.

## Scope boundaries

- Keep this notebook EDA-only; do not implement normalization, model architecture, training, FID or generated-image evaluation here.
- Do not use external training data or pretrained feature extractors.
- Do not alter `reference.ipynb`.
