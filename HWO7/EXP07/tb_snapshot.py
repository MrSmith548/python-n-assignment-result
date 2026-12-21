# -*- coding: utf-8 -*-
"""从 TensorBoard event 文件读取真实标量，绘制 Loss/Accuracy 曲线并保存。
这是本次真实训练产生的数据，不是模拟数据。
"""
import os, glob, csv
from torch.utils.tensorboard import SummaryWriter  # noqa: F401  (确保包可用)
from tensorboard.backend.event_processing.event_accumulator import EventAccumulator
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.abspath(__file__))
runs = sorted(glob.glob(os.path.join(ROOT, "runs", "exp07_*")))
assert runs, "没有找到 runs/exp07_* 日志目录"
logdir = runs[-1]
print("读取日志目录:", logdir)

ea = EventAccumulator(logdir)
ea.Reload()
tags = ea.Tags().get("scalars", [])
print("标量标签:", tags)

def series(tag):
    out = []
    for e in ea.Scalars(tag):
        out.append((e.step, e.value))
    return out

loss = series("Loss/train")
acc = series("Accuracy/test")
print("Loss/train:", loss)
print("Accuracy/test:", acc)

shots = os.path.join(ROOT, "shots")
os.makedirs(shots, exist_ok=True)

# 保存 CSV 证据
with open(os.path.join(shots, "tensorboard_scalars.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["epoch", "Loss/train", "Accuracy/test"])
    d1 = dict(loss); d2 = dict(acc)
    for step in sorted(set(d1) | set(d2)):
        w.writerow([step, d1.get(step, ""), d2.get(step, "")])

# 画曲线（中文字体尽量用系统字体）
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

steps = [s for s, _ in loss]
lv = [v for _, v in loss]
av = [v for _, v in acc]

fig, ax1 = plt.subplots(figsize=(8, 5))
c1 = ax1.plot(steps, lv, "o-", color="#d62728", label="Training Loss")
ax1.set_xlabel("Epoch")
ax1.set_ylabel("Training Loss", color="#d62728")
ax1.tick_params(axis="y", labelcolor="#d62728")
ax1.set_xticks(steps)
ax1.grid(True, alpha=0.3)

ax2 = ax1.twinx()
c2 = ax2.plot(steps, [v * 100 for v in av], "s-", color="#1f77b4", label="Test Accuracy")
ax2.set_ylabel("Test Accuracy (%)", color="#1f77b4")
ax2.tick_params(axis="y", labelcolor="#1f77b4")
ax2.set_ylim(0, 100)

lines = c1 + c2
labels = [l.get_label() for l in lines]
ax1.legend(lines, lines and labels, loc="center right")
plt.title("FashionMNIST on CUDA - TensorBoard Scalars")
plt.tight_layout()
out_png = os.path.join(shots, "tensorboard_curves.png")
plt.savefig(out_png, dpi=150)
plt.close()
print("已保存曲线:", out_png)
