<div align="center">

# 🦷 DentaSeg

**AI-powered teeth segmentation and numbering for panoramic dental X-rays**

[Live Demo](https://dentaseg.vercel.app) · [Notebook](Dental_AI_Project/Teeth_Segmentation_PyTorch.ipynb) · [العربية](README.ar.md)

![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![ONNX](https://img.shields.io/badge/ONNX-005CED?style=flat-square&logo=onnx&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=flat-square&logo=vercel&logoColor=white)

</div>

<p align="center">
  <a href="https://dentaseg.vercel.app"><img src="docs/website.jpg" alt="DentaSeg website" width="800"></a>
</p>

---

## Table of Contents

1. [Overview](#overview)
2. [Results](#results)
3. [Model](#model)
4. [Project Structure](#project-structure)
5. [Getting Started](#getting-started)
6. [Dataset](#dataset)
7. [Disclaimer](#disclaimer)

---

## Overview

DentaSeg reads a panoramic dental X-ray and outlines every tooth. Each tooth gets its own color and its number from 1 to 32.

**How to use it**

| Step | What happens |
|:---:|---|
| 1 | Upload a panoramic X-ray on the [website](https://dentaseg.vercel.app). |
| 2 | The model analyzes it inside your browser. |
| 3 | Every tooth appears colored and numbered. |

**Features**

- Segments and numbers all 32 teeth.
- Runs in the browser, so the X-ray never leaves your device.
- Website in Arabic and English.

---

## Results

Evaluated on the test set (15% of the data).

| Model | Task | Dice | IoU |
|---|---|:---:|:---:|
| Binary U-Net | Teeth vs. background | **0.914** | **0.843** |
| Multiclass U-Net | Tooth numbering (1–32) | **0.880** | **0.786** |

### Segmentation

<img src="Dental_AI_Project/segmentation_results.png" alt="Segmentation results" width="800">

### Tooth Numbering

<img src="Dental_AI_Project/tooth_numbering.png" alt="Tooth numbering" width="800">

### Training Curves

<img src="Dental_AI_Project/training_curves.png" alt="Training curves" width="800">

<details>
<summary><b>Confusion matrix and per-tooth scores</b></summary>
<br>
<img src="Dental_AI_Project/confusion_matrix.png" alt="Confusion matrix" width="700">

Per-tooth precision, recall, Dice and IoU are in [classification_report.csv](Dental_AI_Project/classification_report.csv).
</details>

---

## Model

| | Binary U-Net | Multiclass U-Net |
|---|---|---|
| **Input** | Grayscale X-ray, 256 × 512 | Grayscale X-ray, 256 × 512 |
| **Output** | Tooth / background | 33 classes (32 teeth + background) |
| **Loss** | BCE + Dice | Cross-entropy |
| **Optimizer** | Adam, lr 1e-3 | Adam, lr 1e-4 |
| **Epochs** | 30 | 30 |
| **Starts from** | Scratch | The binary model (transfer learning) |

- **Architecture:** U-Net with 4 encoder levels (32 → 256 channels), a 512-channel bottleneck and a decoder with skip connections.
- **Data split:** 70% train, 15% validation, 15% test.
- **Website:** the multiclass model is exported to ONNX with [export_onnx.py](scripts/export_onnx.py). Its output matches PyTorch exactly.

---

## Project Structure

```
DentaSeg/
├── Dental_AI_Project/        Notebook, trained models and result figures
├── scripts/export_onnx.py    Converts the model for the website
├── website/                  Website (deployed on Vercel)
│   └── model/dentaseg.onnx   Model used by the website
├── docs/                     README images
└── requirements.txt
```

---

## Getting Started

**1. Clone and install**

```bash
git clone https://github.com/MarwaWaheed/DentaSeg.git
cd DentaSeg
pip install -r requirements.txt
```

**2. Train and evaluate**

Open [Teeth_Segmentation_PyTorch.ipynb](Dental_AI_Project/Teeth_Segmentation_PyTorch.ipynb) in Google Colab with a GPU. It downloads the dataset automatically.

**3. Run the website locally**

```bash
python -m http.server 8000 --directory website
```

Then open http://localhost:8000.

---

## Dataset

[Teeth Segmentation on Dental X-ray Images](https://www.kaggle.com/datasets/humansintheloop/teeth-segmentation-on-dental-x-ray-images) by Humans in the Loop (Kaggle).

---

## Disclaimer

DentaSeg is a learning and research project. It is not a medical device and should not be used for diagnosis.

---

<div align="center">

Made by [Marwa Waheed](https://github.com/MarwaWaheed)

</div>
