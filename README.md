# 🦷 DentaSeg

**Live website:** https://dentaseg.vercel.app

## About

DentaSeg is an AI project that reads panoramic dental X-rays and finds every tooth. Each tooth is outlined, colored and numbered from 1 to 32.

The goal is to help dentists and dental students read X-rays faster, follow up on cases and plan treatment such as implants and crowns.

## How It Works

1. **Upload:** the user uploads a panoramic dental X-ray on the website.
2. **Analyze:** the AI model looks at the image and finds where each tooth is.
3. **Result:** every tooth appears outlined, colored and numbered on the X-ray.

## What I Built

**1. The model**

I built a U-Net model in PyTorch and trained it in two stages:

- **Binary model:** separates teeth from the background.
- **Multiclass model:** identifies each tooth and gives it its number (32 teeth + background). I built it on top of the binary model with transfer learning, so it started from what the first model had already learned.

Both models were trained for 30 epochs on X-rays resized to 256 × 512. I used data augmentation (small rotations and brightness/contrast changes) to help the model handle X-rays it has not seen before.

**2. The results**

Tested on X-rays the model never saw during training:

| Model | Dice | IoU |
|---|:---:|:---:|
| Binary (teeth vs. background) | 0.914 | 0.843 |
| Multiclass (tooth numbering) | 0.880 | 0.786 |

**3. The website**

- A website in Arabic and English where anyone can upload an X-ray and see the result.
- The model runs directly in the browser (I converted it from PyTorch to ONNX), so the image never leaves the user's device.
- Deployed on Vercel.

## Dataset

[Teeth Segmentation on Dental X-ray Images](https://www.kaggle.com/datasets/humansintheloop/teeth-segmentation-on-dental-x-ray-images) from Kaggle: panoramic X-rays where every tooth is labeled with its number. I split it into 70% training, 15% validation and 15% testing.

## Tools

Python · PyTorch · OpenCV · Albumentations · ONNX · HTML/CSS/JavaScript · Vercel

---

⚠️ This is a learning project, not a medical device, and it should not be used for diagnosis.
