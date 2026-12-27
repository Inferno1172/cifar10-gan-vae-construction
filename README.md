# CIFAR-10 Generative Image Modelling

A group project preparing CIFAR-10 for experiments with generative adversarial networks (GANs) and variational autoencoders (VAEs). The notebooks currently cover exploratory data analysis and reproducible preprocessing; model training and generation are not yet included.

**Technologies:** Python, TensorFlow, Keras, scikit-learn, NumPy, pandas, Matplotlib, Seaborn

**Academic module:** Deep Learning — Singapore Polytechnic (group project)

## Approach

### Exploratory data analysis

The EDA notebook loads 60,000 colour images across ten classes and creates a fixed, stratified 80/10/10 split (48,000 training, 6,000 validation and 6,000 test images). It investigates:

- Class balance, duplicate images and pixel-value integrity.
- Within-class variation, mean images and RGB versus grayscale information.
- Real-image radial frequency profiles as a reference for later generated-image comparisons.

### Preprocessing

The preprocessing notebook uses the official CIFAR-10 training and test sets separately. It retains 32 × 32 RGB images and integer labels, builds reusable TensorFlow dataset pipelines with both [0, 1] and [-1, 1] pixel ranges, and provides optional deterministic horizontal reflection (disabled by default).

The notebooks intentionally use different split protocols. A consistent protocol should be selected before training or comparing future GAN and VAE models.

## Current status

The saved notebooks document EDA checks and preprocessing verification. No GAN or VAE architecture, trained checkpoint, generated samples or image-generation quality metrics are included yet.

## Repository structure

- [partA_EDA.ipynb](partA_EDA.ipynb) — dataset exploration and evidence-based modelling considerations.
- [partA_Preprocessing.ipynb](partA_Preprocessing.ipynb) — input preparation, scaling, batching and verification.

## Getting started

Create a compatible Python environment and install:

```bash
python -m pip install jupyter tensorflow scikit-learn numpy pandas matplotlib seaborn
```

Open the notebooks with Jupyter from the repository root:

```bash
jupyter notebook
```

Run the EDA and preprocessing notebooks in that order. Both obtain the dataset using `tf.keras.datasets.cifar10.load_data()`; the first download requires an internet connection. No local training dataset needs to be added manually.
