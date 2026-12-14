<div dir="rtl">

<div align="center">

# 🦷 DentaSeg

**تقسيم وترقيم الأسنان في أشعة البانوراما بالذكاء الاصطناعي**

[جرّب الموقع](https://dentaseg.vercel.app) · [النوت بوك](Dental_AI_Project/Teeth_Segmentation_PyTorch.ipynb) · [English](README.md)

</div>

<p align="center">
  <a href="https://dentaseg.vercel.app"><img src="docs/website.jpg" alt="موقع DentaSeg" width="800"></a>
</p>

---

## المحتويات

1. [فكرة المشروع](#فكرة-المشروع)
2. [النتائج](#النتائج)
3. [الموديل](#الموديل)
4. [تشغيل المشروع](#تشغيل-المشروع)
5. [الداتا](#الداتا)
6. [تنبيه](#تنبيه)

---

## فكرة المشروع

DentaSeg بيقرا صورة أشعة بانوراما للأسنان ويحدد كل سنة لوحدها. كل سنة بتاخد لون مختلف ورقمها من 1 لـ 32.

**إزاي تستخدمه**

| الخطوة | اللي بيحصل |
|:---:|---|
| 1 | ارفع صورة أشعة بانوراما على [الموقع](https://dentaseg.vercel.app). |
| 2 | الموديل بيحللها جوه المتصفح. |
| 3 | كل سنة بتظهر ملونة ومترقمة. |

**المميزات**

- بيحدد ويرقّم الـ 32 سنة.
- بيشتغل جوه المتصفح، فصورة الأشعة مش بتطلع من جهازك.
- الموقع بالعربي والإنجليزي.

---

## النتائج

على بيانات الاختبار (15% من الداتا).

| الموديل | المهمة | Dice | IoU |
|---|---|:---:|:---:|
| Binary U-Net | سنان مقابل خلفية | **0.914** | **0.843** |
| Multiclass U-Net | ترقيم السنان (1–32) | **0.880** | **0.786** |

### تحديد السنان

<img src="Dental_AI_Project/segmentation_results.png" alt="نتائج التحديد" width="800">

### ترقيم السنان

<img src="Dental_AI_Project/tooth_numbering.png" alt="ترقيم السنان" width="800">

### منحنيات التدريب

<img src="Dental_AI_Project/training_curves.png" alt="منحنيات التدريب" width="800">

---

## الموديل

- **المعمارية:** U-Net، فيه 4 مستويات Encoder وBottleneck و Decoder بـ Skip connections.
- **المدخل:** صورة أشعة رمادي بمقاس 256 × 512.
- **الموديل الأول (Binary):** بيفرّق بين السنان والخلفية. اتدرب 30 epoch بـ BCE + Dice loss.
- **الموديل التاني (Multiclass):** بيرقّم كل سنة (33 كلاس: 32 سنة + الخلفية). اتبنى على الموديل الأول (Transfer learning) واتدرب 30 epoch.
- **تقسيم الداتا:** 70% تدريب، 15% Validation، 15% اختبار.
- **على الموقع:** الموديل متحوّل لـ ONNX بـ [export_onnx.py](scripts/export_onnx.py)، ونتيجته مطابقة لـ PyTorch.

---

## تشغيل المشروع

</div>

```bash
git clone https://github.com/MarwaWaheed/DentaSeg.git
cd DentaSeg
pip install -r requirements.txt
python -m http.server 8000 --directory website
```

<div dir="rtl">

بعدها افتح http://localhost:8000. ولو عايز تدرّب الموديل، افتح [النوت بوك](Dental_AI_Project/Teeth_Segmentation_PyTorch.ipynb) على Google Colab بـ GPU.

---

## الداتا

[Teeth Segmentation on Dental X-ray Images](https://www.kaggle.com/datasets/humansintheloop/teeth-segmentation-on-dental-x-ray-images) من Humans in the Loop على Kaggle.

---

## تنبيه

DentaSeg مشروع للتعلم والبحث، ومش جهاز طبي، ومينفعش يتستخدم في التشخيص.

---

<div align="center">

عمل [Marwa Waheed](https://github.com/MarwaWaheed)

</div>

</div>
