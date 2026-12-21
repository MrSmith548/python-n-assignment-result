# HWO7 作业汇总

本仓库包含学号 20244081132（唐林）的实验 07 与 HW07 作业。

## 目录结构

- `EXP07/` — PyTorch CUDA 训练 FashionMNIST + TensorBoard 曲线
  - `20244081132_唐林_exp07实验报告.docx` / `.pdf` — 实验报告（含真实截图）
  - `exp07_run.py` — 主程序（训练 + 写 TensorBoard 日志）
  - `exp07_prepare.py` / `tb_snapshot.py` — 环境自检、曲线导出辅助脚本
  - `shots/` — 真实运行证据（环境自检、每轮输出、TensorBoard 截图）
  - `runs/` — TensorBoard 原始 event 文件
  - `现场演示页.html` / `运行结果页.html` — 演示用页面
- `HW07/` — Neo4j / Cypher 图数据库查询作业
  - `20244081132_唐林_hw07.ipynb` / `预览.html` — Notebook 及预览
  - `build_hw07.py` / `run_hw07.py` — 构建与运行脚本
  - `data/` — 六个 CSV 数据集
  - `shots/` — 真实查询结果截图

## 环境

- EXP07: conda `exp01`（Python 3.10），PyTorch 2.5.1+cu121，CUDA 12.1，RTX 4060 Laptop
- HW07: Kuzu 嵌入式 Cypher 引擎（附 Neo4j 原生 Cypher 对照）

> 说明：FashionMNIST 数据集体积较大（约 84MB），未纳入仓库；`exp07_run.py` 中
> `download=True`，运行时会自动下载或从本地 `data/` 目录加载。
