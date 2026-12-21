# -*- coding: utf-8 -*-
"""把真实运行日志渲染成代码块风格的 PNG，便于插入实验报告。"""
import os
from PIL import Image, ImageDraw, ImageFont

SHOTS = os.path.dirname(os.path.abspath(__file__))

def find_font(sz, bold=False, chinese=False):
    if chinese:
        candidates = [r"C:\Windows\Fonts\msyh.ttc", r"C:\Windows\Fonts\simhei.ttf"]
    else:
        candidates = [
            r"C:\Windows\Fonts\consolab.ttf" if bold else r"C:\Windows\Fonts\consola.ttf",
            r"C:\Windows\Fonts\consola.ttf",
            r"C:\Windows\Fonts\simhei.ttf",
        ]
    for p in candidates:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, sz)
            except Exception:
                pass
    return ImageFont.load_default()

def render(lines, outname, title):
    font = find_font(17, chinese=True)   # 正文含中文前缀，用微软雅黑
    ftitle = find_font(20, bold=True, chinese=True)
    pad = 28
    line_h = 30
    width = 1000
    # 估算高度
    n = len(lines)
    height = pad * 2 + 44 + n * line_h
    img = Image.new("RGB", (width, height), (30, 32, 38))
    d = ImageDraw.Draw(img)
    # 标题栏
    d.rectangle([0, 0, width, 46], fill=(45, 48, 56))
    d.text((pad, 12), title, font=ftitle, fill=(220, 220, 220))
    y = 60
    palette = [
        (200, 230, 200),  # greenish
        (170, 210, 250),
        (240, 220, 160),
    ]
    for i, ln in enumerate(lines):
        color = (215, 218, 224)
        if ln.startswith("显卡") or ln.startswith("Python") or ln.startswith("torch") or ln.startswith("CUDA") or ln.startswith("GPU") or ln.startswith("FashionMNIST") or ln.startswith("TensorBoard"):
            color = palette[1]
        elif ln.startswith("Epoch"):
            color = palette[0]
        elif "Laptop" in ln or "available" in ln:
            color = palette[2]
        d.text((pad, y), ln, font=font, fill=color)
        y += line_h
    out = os.path.join(SHOTS, outname)
    img.save(out)
    print("saved", out, img.size)

with open(os.path.join(SHOTS, "exp07_env_check.txt"), encoding="utf-8", errors="replace") as f:
    env_lines = [l.rstrip("\n") for l in f if l.strip()]
# 只保留关键自检行，去掉 Downloading/Extracting 噪音
env_keep = [l for l in env_lines if not (l.startswith("Downloading") or l.startswith("Using downloaded") or l.startswith("Extracting"))]
render(env_keep, "env_check_render.png", "EXP07 环境自检 - conda exp01 / PyTorch CUDA / FashionMNIST")

with open(os.path.join(SHOTS, "exp07_training_output.txt"), encoding="utf-8", errors="replace") as f:
    train_lines = [l.rstrip("\n") for l in f if l.strip()]
render(train_lines, "training_render.png", "EXP07 现场运行 - FashionMNIST CUDA 训练 5 epochs")
