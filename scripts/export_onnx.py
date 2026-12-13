"""Export the trained multiclass U-Net to ONNX so the website can run it in the browser.

Usage:
    python scripts/export_onnx.py

Reads  Dental_AI_Project/final_dental_ai_model.pth
Writes website/model/dentaseg.onnx

The exported graph takes a normalized grayscale X-ray of shape (1, 1, 256, 512)
and returns one class id per pixel (0 = background, 1-32 = tooth number).
"""
from pathlib import Path

import torch
import torch.nn as nn

ROOT = Path(__file__).resolve().parent.parent
CHECKPOINT = ROOT / "Dental_AI_Project" / "final_dental_ai_model.pth"
OUTPUT = ROOT / "website" / "model" / "dentaseg.onnx"


class DoubleConv(nn.Module):
    def __init__(self, in_channels, out_channels):
        super().__init__()
        self.conv = nn.Sequential(
            nn.Conv2d(in_channels, out_channels, 3, padding=1),
            nn.BatchNorm2d(out_channels),
            nn.ReLU(inplace=True),
            nn.Conv2d(out_channels, out_channels, 3, padding=1),
            nn.BatchNorm2d(out_channels),
            nn.ReLU(inplace=True),
        )

    def forward(self, x):
        return self.conv(x)


class UNet(nn.Module):
    def __init__(self, num_classes=1):
        super().__init__()
        self.enc1 = DoubleConv(1, 32)
        self.enc2 = DoubleConv(32, 64)
        self.enc3 = DoubleConv(64, 128)
        self.enc4 = DoubleConv(128, 256)
        self.pool = nn.MaxPool2d(2)
        self.bottleneck = DoubleConv(256, 512)
        self.up4 = nn.ConvTranspose2d(512, 256, 2, stride=2)
        self.dec4 = DoubleConv(512, 256)
        self.up3 = nn.ConvTranspose2d(256, 128, 2, stride=2)
        self.dec3 = DoubleConv(256, 128)
        self.up2 = nn.ConvTranspose2d(128, 64, 2, stride=2)
        self.dec2 = DoubleConv(128, 64)
        self.up1 = nn.ConvTranspose2d(64, 32, 2, stride=2)
        self.dec1 = DoubleConv(64, 32)
        self.output = nn.Conv2d(32, num_classes, kernel_size=1)

    def forward(self, x):
        e1 = self.enc1(x)
        e2 = self.enc2(self.pool(e1))
        e3 = self.enc3(self.pool(e2))
        e4 = self.enc4(self.pool(e3))
        b = self.bottleneck(self.pool(e4))
        d4 = self.dec4(torch.cat([self.up4(b), e4], dim=1))
        d3 = self.dec3(torch.cat([self.up3(d4), e3], dim=1))
        d2 = self.dec2(torch.cat([self.up2(d3), e2], dim=1))
        d1 = self.dec1(torch.cat([self.up1(d2), e1], dim=1))
        return self.output(d1)


class WithArgmax(nn.Module):
    """Return the class id per pixel instead of 33 score maps (much smaller output)."""

    def __init__(self, net):
        super().__init__()
        self.net = net

    def forward(self, x):
        return self.net(x).argmax(dim=1).to(torch.uint8)


def main():
    ckpt = torch.load(CHECKPOINT, map_location="cpu", weights_only=False)
    num_classes = ckpt["num_classes"]
    height, width = ckpt["image_size"]

    model = UNet(num_classes)
    model.load_state_dict(ckpt["model_state_dict"])
    model.eval()

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    dummy = torch.randn(1, 1, height, width)
    torch.onnx.export(
        WithArgmax(model),
        dummy,
        OUTPUT,
        input_names=["image"],
        output_names=["labels"],
        opset_version=17,
        dynamo=False,
    )
    print(f"Saved {OUTPUT} ({OUTPUT.stat().st_size / 1e6:.1f} MB), "
          f"classes={num_classes}, size={height}x{width}")


if __name__ == "__main__":
    main()
