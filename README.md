# CIFAR-10 GAN and VAE Image Generation

A group project comparing generative adversarial networks (GANs) and variational autoencoders (VAEs) on CIFAR-10. The experiments examine how accurately each model generates 32 × 32 colour images and how much of the variation in the original dataset it captures.

**Technologies:** Python, TensorFlow, Keras, scikit-learn, NumPy, pandas, SciPy, Matplotlib, Seaborn

**Academic module:** Deep Learning — Singapore Polytechnic (group project)

## Approach

- Explore class balance, colour information and variation within each of the ten CIFAR-10 classes.
- Compare three β-VAE variants, a conditional DCGAN and an unconditional WGAN-GP.
- Tune the conditional DCGAN using spatial label conditioning, separate learning rates, exponential moving average (EMA) weights, mode-seeking loss and spectral normalisation.
- Select checkpoints using validation Fréchet Inception Distance (FID) and evaluate image quality, diversity and class consistency on held-out data.

## Results

The conditional DCGAN performed best in the initial comparison. In the follow-up experiment, the EMA generator achieved the lowest mean FID, while the raw continuation had the highest recall.

| Generator | FID ↓ | Precision ↑ | Recall ↑ |
| --- | ---: | ---: | ---: |
| Baseline cDCGAN | 40.39 ± 0.18 | 0.6238 | 0.4021 |
| Spatial conditioning and adjusted learning rates | 37.17 ± 0.57 | 0.6354 | 0.3878 |
| Raw continuation | 34.60 ± 0.32 | 0.6387 | 0.4339 |
| EMA continuation | **32.35 ± 0.07** | **0.6475** | 0.4261 |

These four runs use the same 5,000-image evaluation protocol across three generation seeds. The selected EMA checkpoint came from epoch 70, after 50 shared training epochs and 20 continuation epochs.

## Repository structure

- [partA.ipynb](partA.ipynb) — complete experiments, saved outputs and evaluation.
- [partA_HTML.html](partA_HTML.html) — exported notebook for offline viewing.
- [partA_best_weights.h5](partA_best_weights.h5) — supplied generator weights.
- [partA_1000_images.zip](partA_1000_images.zip) — 1,000 generated PNG images.
- [figures/](figures/) — training curves, checkpoint comparisons and evaluation plots.
- [partA_EDA.ipynb](partA_EDA.ipynb) and [partA_Preprocessing.ipynb](partA_Preprocessing.ipynb) — earlier exploratory notebooks.

## Getting started

```bash
python -m pip install jupyter tensorflow scikit-learn numpy pandas scipy matplotlib seaborn
jupyter notebook partA.ipynb
```

Run the complete notebook from the repository root. The first run downloads CIFAR-10 and pretrained evaluation weights. Training all models takes substantial compute time. The default `FRESH_RUN = True` clears previous run directories before retraining, so back up any local checkpoints first.

To inspect the results without training, download the HTML export and open it locally.
