# 🦷 DentaSeg

**Live website:** https://dentaseg.vercel.app

## About

DentaSeg is an AI project that reads panoramic dental X-rays and finds every tooth. Each tooth is outlined, colored and numbered from 1 to 32.

I built a U-Net model in PyTorch and trained it in two stages:

- **Binary model:** separates teeth from the background (Dice 0.914, IoU 0.843).
- **Multiclass model:** identifies and numbers each tooth (Dice 0.880, IoU 0.786).

I also built a bilingual website (Arabic and English) where anyone can upload an X-ray and see the result. The model runs directly in the browser, so the image never leaves the user's device.
