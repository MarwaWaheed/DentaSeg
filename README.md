# 🦷 DentaSeg — Teeth Segmentation with PyTorch

**DentaSeg** is a deep-learning project that reads **panoramic dental X-rays** and outlines every tooth, pixel by pixel, using a **U-Net** built in **PyTorch**.

🌐 **Live demo:** https://dentaseg.vercel.app. Upload a panoramic X-ray and the model runs right in your browser (ONNX Runtime Web), so no image ever leaves your computer.

It has two models:

| Model | What it does | Test Dice | Test IoU |
|---|---|---|---|
| **Binary U-Net** | Separates teeth from background | **0.914** | **0.843** |
| **Multiclass U-Net** | Finds each tooth and gives it its number (1–32) | **0.880** | **0.786** |

> **بالعربي:** DentaSeg مشروع ذكاء اصطناعي بيقرا أشعة البانوراما للأسنان ويحدد كل سنة لوحدها ويرقّمها (من 1 لـ 32)، باستخدام موديل U-Net مبني بـ PyTorch.

## Results

**Segmentation results**

![Segmentation results](Dental_AI_Project/segmentation_results.png)

**Tooth numbering**

![Tooth numbering](Dental_AI_Project/tooth_numbering.png)

**Training curves**

![Training curves](Dental_AI_Project/training_curves.png)

**Confusion matrix**

![Confusion matrix](Dental_AI_Project/confusion_matrix.png)

Per-tooth precision, recall, Dice and IoU are in [`classification_report.csv`](Dental_AI_Project/classification_report.csv).

## How it works

1. **Upload the X-ray:** a panoramic dental X-ray, converted to grayscale and resized to 256 × 512.
2. **AI analyzes it:** a U-Net (encoder, decoder and skip connections) predicts a label for every pixel.
3. **Get the result:** every tooth is outlined, colored and numbered on the X-ray.

Training details:
- **Binary model:** BCE + Dice loss, Adam (lr 1e-3), 30 epochs, augmentation with rotation and brightness/contrast.
- **Multiclass model:** transfer learning from the binary model, with the output layer replaced by 33 classes (32 teeth + background). Trained with cross-entropy, Adam (lr 1e-4), 30 epochs.
- **Data split:** 70% train, 15% validation, 15% test.

## Project structure

```
DentaSeg/
├── Dental_AI_Project/
│   ├── Teeth_Segmentation_PyTorch.ipynb   # full notebook: data, training, evaluation
│   ├── best_unet.pth                      # binary U-Net weights
│   ├── best_multiclass_unet.pth           # multiclass U-Net weights
│   ├── final_dental_ai_model.pth          # multiclass model + config (classes, image size, normalization)
│   ├── class_mapping.json
│   ├── results.json
│   ├── classification_report.csv
│   └── *.png                              # result figures
├── scripts/export_onnx.py                # converts the multiclass model to ONNX for the website
├── website/                               # project website (deployed on Vercel)
│   └── model/dentaseg.onnx                # the multiclass model, run in the browser
├── requirements.txt
└── README.md
```

## Run it

```bash
git clone https://github.com/MarwaWaheed/DentaSeg.git
cd DentaSeg
pip install -r requirements.txt
jupyter notebook Dental_AI_Project/Teeth_Segmentation_PyTorch.ipynb
```

The notebook was written for Google Colab with a GPU. It downloads the dataset automatically with `kagglehub`.

## Dataset

[Teeth Segmentation on Dental X-ray Images](https://www.kaggle.com/datasets/humansintheloop/teeth-segmentation-on-dental-x-ray-images) by Humans in the Loop, on Kaggle.

## Disclaimer

This is a research and learning project. It is not a medical device and must not be used for diagnosis.
