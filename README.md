<div align="center">

# 🦷 DentaSeg

### Your AI assistant for reading dental X-rays

**Finds, segments and numbers every tooth (1–32) in panoramic dental X-rays, with a U-Net built in PyTorch.**

[![Live demo](https://img.shields.io/badge/Live%20demo-dentaseg.vercel.app-14a39a?style=for-the-badge&logo=vercel&logoColor=white)](https://dentaseg.vercel.app)

![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![U-Net](https://img.shields.io/badge/Model-U--Net-0b5f59?style=flat-square)
![ONNX](https://img.shields.io/badge/ONNX%20Runtime%20Web-005CED?style=flat-square&logo=onnx&logoColor=white)
![Dice](https://img.shields.io/badge/Dice-0.914-14a39a?style=flat-square)
![IoU](https://img.shields.io/badge/IoU-0.843-14a39a?style=flat-square)
![Languages](https://img.shields.io/badge/Website-العربية%20%7C%20English-0b5f59?style=flat-square)

<a href="https://dentaseg.vercel.app"><img src="docs/website.jpg" alt="DentaSeg website" width="820"></a>

</div>

---

## ✨ What it does

Upload a panoramic dental X-ray to the **[live website](https://dentaseg.vercel.app)** and DentaSeg:

1. 📤 **Takes your X-ray.** Drag it in or click to upload.
2. 🧠 **Analyzes it with AI.** The trained U-Net runs right inside your browser.
3. 🦷 **Shows the result.** Every tooth is outlined, colored and numbered from 1 to 32.

🔒 **Private by design:** the model runs on your own device with ONNX Runtime Web, so your X-ray is never uploaded to a server.

> **بالعربي:** DentaSeg مشروع ذكاء اصطناعي بيقرا أشعة البانوراما للأسنان، ويحدد كل سنة لوحدها ويلوّنها ويرقّمها من 1 لـ 32. ده بيساعد دكاترة وطلبة الأسنان يقروا الأشعة أسرع، ويتابعوا الحالات، ويخططوا للعلاج زي الزرعات والتيجان. جرّبه على **[dentaseg.vercel.app](https://dentaseg.vercel.app)**، والموقع بالعربي والإنجليزي.

## 📊 Results

Scores on the held-out test set (15% of the data):

| Model | What it does | Dice | IoU |
|---|---|:---:|:---:|
| **Binary U-Net** | Separates teeth from background | **0.914** | **0.843** |
| **Multiclass U-Net** | Finds each tooth and gives it its number (1–32) | **0.880** | **0.786** |

Per-tooth precision, recall, Dice and IoU are in [`classification_report.csv`](Dental_AI_Project/classification_report.csv).

<table>
  <tr>
    <td align="center"><b>Segmentation</b><br><img src="Dental_AI_Project/segmentation_results.png" width="400"></td>
    <td align="center"><b>Tooth numbering</b><br><img src="Dental_AI_Project/tooth_numbering.png" width="400"></td>
  </tr>
  <tr>
    <td align="center"><b>Training curves</b><br><img src="Dental_AI_Project/training_curves.png" width="400"></td>
    <td align="center"><b>Confusion matrix</b><br><img src="Dental_AI_Project/confusion_matrix.png" width="400"></td>
  </tr>
</table>

## 🧠 How the model works

- **Input:** a grayscale panoramic X-ray, resized to 256 × 512 and normalized.
- **Architecture:** U-Net with a 4-level encoder (32 → 256 channels), a 512-channel bottleneck, and a decoder with skip connections.
- **Binary model:** BCE + Dice loss, Adam (lr 1e-3), 30 epochs, augmented with rotation and brightness/contrast.
- **Multiclass model:** transfer learning from the binary model, with the output layer replaced by 33 classes (32 teeth + background). Trained with cross-entropy, Adam (lr 1e-4), 30 epochs.
- **Data split:** 70% train · 15% validation · 15% test.
- **On the website:** the multiclass model is exported to ONNX ([`scripts/export_onnx.py`](scripts/export_onnx.py)). Its output matches PyTorch pixel for pixel.

## 📁 Project structure

```
DentaSeg/
├── Dental_AI_Project/
│   ├── Teeth_Segmentation_PyTorch.ipynb   # full notebook: data, training, evaluation
│   ├── best_unet.pth                      # binary U-Net weights
│   ├── best_multiclass_unet.pth           # multiclass U-Net weights
│   ├── final_dental_ai_model.pth          # multiclass model + config (classes, image size, normalization)
│   ├── class_mapping.json · results.json · classification_report.csv
│   └── *.png                              # result figures
├── scripts/export_onnx.py                 # converts the multiclass model to ONNX for the website
├── website/                               # the website, deployed on Vercel
│   ├── index.html
│   └── model/dentaseg.onnx                # the multiclass model, run in the browser
├── docs/website.jpg
└── requirements.txt
```

## 🚀 Run it yourself

```bash
git clone https://github.com/MarwaWaheed/DentaSeg.git
cd DentaSeg
pip install -r requirements.txt

# train / evaluate (written for Google Colab with a GPU; downloads the dataset with kagglehub)
jupyter notebook Dental_AI_Project/Teeth_Segmentation_PyTorch.ipynb

# rebuild the model used by the website
pip install onnx
python scripts/export_onnx.py

# preview the website locally
python -m http.server 8000 --directory website
```

## 📚 Dataset

[Teeth Segmentation on Dental X-ray Images](https://www.kaggle.com/datasets/humansintheloop/teeth-segmentation-on-dental-x-ray-images) by Humans in the Loop, on Kaggle.

## ⚠️ Disclaimer

DentaSeg is a research and learning project. It is **not** a medical device and must not be used for diagnosis.

---

<div align="center">Made with 🦷 and PyTorch by <a href="https://github.com/MarwaWaheed">Marwa Waheed</a></div>
