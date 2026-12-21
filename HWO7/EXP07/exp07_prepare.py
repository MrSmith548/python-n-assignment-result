# -*- coding: utf-8 -*-
"""EXP07 运行前检查：确认 CUDA 与本地 FashionMNIST 数据集就绪。"""
import os, sys
import torch
from torchvision import datasets

print("Python:", sys.version.split()[0])
print("torch:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())
if torch.cuda.is_available():
    print("GPU:", torch.cuda.get_device_name(0))
    print("torch CUDA:", torch.version.cuda)

root = r"C:/Users/Administrator/WorkBuddy/2026-11-24-16-38-21/EXP07作业/data"
train = datasets.FashionMNIST(root=root, train=True, download=True)
test = datasets.FashionMNIST(root=root, train=False, download=True)
print("FashionMNIST train:", len(train), "test:", len(test))
