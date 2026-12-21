# 实验 07：PyTorch CUDA 与 TensorBoard 观察 FashionMNIST 训练

学号：20244081132　姓名：唐林

## 实验要求
在配有 NVIDIA 显卡的电脑上现场运行 PDF 中唯一的 Python 代码框：用 PyTorch 在 CUDA GPU 上训练 FashionMNIST，并在 TensorBoard 查看每个 epoch 的训练损失与测试准确率。**不提交 ipynb 文件**。老师现场核对显卡名称、每轮输出和 TensorBoard 曲线。

## 交付文件
- `20244081132_唐林_exp07实验报告.docx` —— 实验报告（7 页，含 4 张真实截图）
- `20244081132_唐林_exp07实验报告.pdf` —— 同上 PDF 版，便于快速查看
- `exp07_run.py` —— 现场运行代码（与 PDF 代码框逐行一致）
- `exp07_prepare.py` —— 环境自检代码
- `tb_snapshot.py` —— 从 TensorBoard event 文件读取真实标量并绘制曲线
- `shots/` —— 全部真实运行证据（见下）
- `runs/exp07_20261215_170203/events.out.tfevents.*` —— TensorBoard 原始日志

## 运行环境
- conda 环境 `exp01`（Python 3.10.22）
- PyTorch 2.5.1+cu121，torchvision 0.20.1，TensorBoard 2.22.0，matplotlib 3.10.9，numpy 2.2.6
- GPU：NVIDIA GeForce RTX 4060 Laptop GPU（8 GB），PyTorch CUDA 12.1
- 数据集：FashionMNIST（60000 训练 / 10000 测试），本地 `data/FashionMNIST/raw/`

## 真实结果
| Epoch | Training Loss | Test Accuracy |
|-------|---------------|---------------|
| 1 | 0.6778 | 81.65% |
| 2 | 0.4549 | 83.79% |
| 3 | 0.4104 | 84.99% |
| 4 | 0.3834 | 85.29% |
| 5 | 0.3640 | 85.81% |

## 复现步骤
```bash
# 1. 环境自检（打印显卡 / CUDA / 数据集）
conda activate exp01
python exp07_prepare.py

# 2. 现场运行训练（5 epochs，输出写入 runs/）
python exp07_run.py

# 3. 从 event 文件生成曲线图
python tb_snapshot.py

# 4. 启动 TensorBoard 查看 SCALARS 曲线
tensorboard serve --logdir runs --port 6006 --host 127.0.0.1
# 浏览器打开 http://127.0.0.1:6006/#scalars
```

## shots/ 目录说明
- `exp07_env_check.txt` —— 环境自检原始输出
- `exp07_training_output.txt` —— 5 轮训练原始输出
- `env_check_render.png` / `training_render.png` —— 上述输出的图片化（报告图 1、2）
- `tensorboard_page.png` —— TensorBoard SCALARS 页面真实截图（报告图 3）
- `tensorboard_curves.png` —— event 文件真实数据绘制的曲线（报告图 4）
- `tensorboard_scalars.csv` —— 曲线对应的数值
- `build_report.py` / `render_text.py` —— 报告与图片生成脚本，可重跑

## 说明
官方 PyTorch 源下载 torch 很慢，改用上海交通大学镜像（mirror.sjtu.edu.cn/pytorch-wheels/cu121）下载 wheel 后本地安装，并用 `zipfile.testzip()` 校验完整性。Windows 版 wheel 已内置 CUDA 运行时，无需单独安装 CUDA Toolkit。
