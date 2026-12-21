# -*- coding: utf-8 -*-
"""基于实验报告模板生成 EXP07 实验报告，保留封面格式，插入真实运行截图。"""
import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

TPL = r"C:\Users\Administrator\Downloads\实验报告模板 (9).docx"
OUT = r"C:\Users\Administrator\WorkBuddy\2026-11-24-16-38-21\EXP07作业\20244081132_唐林_exp07实验报告.docx"
SHOTS = r"C:\Users\Administrator\WorkBuddy\2026-11-24-16-38-21\EXP07作业\shots"

doc = Document(TPL)
body = doc.element.body

# 删除封面之后（第一个 Heading1 "一、实验目的" 起）的所有元素，保留 sectPr
children = list(body.iterchildren())
cut = None
for i, el in enumerate(children):
    texts = el.findall('.//' + qn('w:t'))
    t = ''.join(x.text or '' for x in texts)
    if t.strip() == '一、实验目的':
        cut = i
        break
assert cut is not None
for el in children[cut:]:
    if el.tag == qn('w:sectPr'):
        continue
    body.remove(el)

def para(text='', style=None, bold=False, size=None, align=None, indent=False):
    p = doc.add_paragraph(style=style)
    if text:
        r = p.add_run(text)
        if bold: r.bold = True
        if size: r.font.size = Pt(size)
    if align is not None: p.alignment = align
    if indent:
        p.paragraph_format.left_indent = Pt(21)
    return p

def h1(text): return para(text, style='Heading 1')
def h3(text): return para(text, style='Heading 3', bold=True, size=16)

def set_cell_border(cell):
    tcPr = cell._tc.get_or_add_tcPr()
    borders = tcPr.find(qn('w:tcBorders'))
    if borders is None:
        borders = doc.element.makeelement(qn('w:tcBorders'), {})
        tcPr.append(borders)
    for edge in ('top', 'left', 'bottom', 'right'):
        tag = qn('w:' + edge)
        el = borders.find(tag)
        if el is None:
            el = doc.element.makeelement(tag, {})
            borders.append(el)
        el.set(qn('w:val'), 'single')
        el.set(qn('w:sz'), '6')
        el.set(qn('w:color'), '808080')

def add_table(headers, rows):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Normal Table'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for cell in t.rows[0].cells:
        set_cell_border(cell)
    hdr = t.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = ''
        r = hdr[i].paragraphs[0].add_run(h)
        r.bold = True
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = str(v)
            set_cell_border(cells[i])
    return t

def add_shot(name, caption, width_in=6.0, max_height_in=4.6):
    from PIL import Image as PILImage
    img = PILImage.open(os.path.join(SHOTS, name))
    ratio = img.height / img.width
    h = width_in * ratio
    if h > max_height_in:
        h = max_height_in
        width_in = h / ratio
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.add_picture(os.path.join(SHOTS, name), width=Inches(width_in))
    cp = para(caption, align=WD_ALIGN_PARAGRAPH.CENTER)
    for r in cp.runs:
        r.font.size = Pt(10.5)
        r.font.color.rgb = RGBColor(0x40, 0x40, 0x40)
    return p

# ============ 一、实验目的 ============
h1('一、实验目的')
para('理解 PyTorch 在 CUDA GPU 上进行模型训练的基本流程，能够检查本机 NVIDIA 显卡与 CUDA 环境是否被 PyTorch 正确识别。')
para('掌握用 torch、torchvision 加载 FashionMNIST 数据集，用 DataLoader 组织小批量数据，并搭建简单的全连接神经网络进行分类训练。')
para('学会使用 TensorBoard 的 SummaryWriter 记录每个 epoch 的训练损失与测试准确率，并在 TensorBoard 网页中查看标量曲线的变化趋势。')

# ============ 二、实验环境 ============
h1('二、实验环境')
para('操作系统与运行环境：Windows 11 主机，conda 环境 exp01（Python 3.10.22）。Jupyter Notebook / VS Code 均可作为现场运行平台。')
para('深度学习框架：PyTorch 2.5.1+cu121，torchvision 0.20.1，TensorBoard 2.22.0，matplotlib 3.10.9，numpy 2.2.6。')
para('硬件：NVIDIA GeForce RTX 4060 Laptop GPU（8 GB 显存），驱动 616.92，CUDA UMD 13.4；PyTorch 使用的 CUDA 版本为 12.1。')
para('数据集：FashionMNIST（训练集 60000 张、测试集 10000 张），首次运行自动下载并解压到 data/FashionMNIST/raw 目录。')
para('说明：实验要求"不提交 ipynb 文件"，因此本报告以运行脚本、环境自检输出、训练输出与 TensorBoard 曲线截图作为现场核对材料。')

# ============ 三、实验步骤 ============
h1('三、实验步骤')
para('1. 环境准备：在 conda exp01 中安装支持 CUDA 12.1 的 torch 与 torchvision，安装 tensorboard、matplotlib、numpy。')
para('2. 环境自检：打印 Python / torch 版本，检查 torch.cuda.is_available()，输出显卡名称与 CUDA 版本，并验证 FashionMNIST 数据集能否正常加载（60000/10000）。')
para('3. 现场运行唯一代码框：设置 device = cuda，加载训练与测试集，搭建 Flatten → Linear(784,128) → ReLU → Linear(128,10) 模型，使用 CrossEntropyLoss 与 Adam(lr=0.001)。')
para('4. 训练 5 个 epoch：每轮遍历训练集计算并回传损失，随后在测试集上统计准确率；用 SummaryWriter 把 Loss/train 与 Accuracy/test 写入 runs/exp07_时间戳 目录，并 flush。')
para('5. 查看曲线：启动 TensorBoard 服务（serve --logdir runs --port 6006），在 SCALARS 页面查看两条曲线；同时从 event 文件读取真实标量，用 matplotlib 绘制曲线作为备份图。')

h3('现场运行代码（与 PDF 代码框一致）')
code = ('from datetime import datetime\n'
        'import torch\n'
        'from torch import nn\n'
        'from torch.utils.data import DataLoader\n'
        'from torch.utils.tensorboard import SummaryWriter\n'
        'from torchvision import datasets, transforms\n\n'
        'assert torch.cuda.is_available(), "当前 Python 环境无法使用 CUDA GPU"\n'
        'device = torch.device("cuda")\n'
        'print("显卡：", torch.cuda.get_device_name(0))\n'
        'print("PyTorch 使用的 CUDA 版本：", torch.version.cuda)\n\n'
        'train_data = datasets.FashionMNIST(root="data", train=True, download=True, transform=transforms.ToTensor())\n'
        'test_data  = datasets.FashionMNIST(root="data", train=False, download=True, transform=transforms.ToTensor())\n'
        'train_loader = DataLoader(train_data, batch_size=256, shuffle=True)\n'
        'test_loader  = DataLoader(test_data, batch_size=512)\n\n'
        'model = nn.Sequential(nn.Flatten(), nn.Linear(28*28, 128), nn.ReLU(), nn.Linear(128, 10)).to(device)\n'
        'loss_fn = nn.CrossEntropyLoss()\n'
        'optimizer = torch.optim.Adam(model.parameters(), lr=0.001)\n'
        'log_dir = "runs/exp07_" + datetime.now().strftime("%Y%m%d_%H%M%S")\n\n'
        'writer = SummaryWriter(log_dir)\n'
        'for epoch in range(1, 6):\n'
        '    model.train(); loss_sum = 0.0\n'
        '    for images, labels in train_loader:\n'
        '        images, labels = images.to(device), labels.to(device)\n'
        '        optimizer.zero_grad()\n'
        '        loss = loss_fn(model(images), labels)\n'
        '        loss.backward(); optimizer.step()\n'
        '        loss_sum += loss.item() * images.size(0)\n'
        '    train_loss = loss_sum / len(train_data)\n\n'
        '    model.eval(); correct = 0\n'
        '    with torch.no_grad():\n'
        '        for images, labels in test_loader:\n'
        '            predictions = model(images.to(device)).argmax(dim=1)\n'
        '            correct += (predictions == labels.to(device)).sum().item()\n'
        '    test_accuracy = correct / len(test_data)\n\n'
        '    writer.add_scalar("Loss/train", train_loss, epoch)\n'
        '    writer.add_scalar("Accuracy/test", test_accuracy, epoch)\n'
        '    writer.flush()\n'
        '    print(f"Epoch {epoch}: train loss={train_loss:.4f}, test accuracy={test_accuracy:.2%}")\n\n'
        'writer.close()\n'
        'print("TensorBoard 日志目录：", log_dir)')
cp = para(code)
for r in cp.runs:
    r.font.name = 'Consolas'
    r.font.size = Pt(8.5)
    r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Consolas')

# ============ 四、实验结果 ============
h1('四、实验结果')
h3('4.1 环境与显卡核对')
para('现场运行打印出显卡名称 NVIDIA GeForce RTX 4060 Laptop GPU、CUDA 版本 12.1，torch.cuda.is_available() 为 True，确认 PyTorch 正确使用了 GPU。数据集加载正常：训练集 60000 张、测试集 10000 张。')
add_shot('env_check_render.png', '图 1  环境自检输出（显卡、CUDA、数据集，真实运行）')

h3('4.2 每轮训练输出')
para('在 GPU 上完成 5 个 epoch 训练，损失持续下降、准确率持续上升，输出如下。')
add_table(['Epoch', 'Training Loss', 'Test Accuracy'], [
    ['1', '0.6778', '81.65%'],
    ['2', '0.4549', '83.79%'],
    ['3', '0.4104', '84.99%'],
    ['4', '0.3834', '85.29%'],
    ['5', '0.3640', '85.81%'],
])
add_shot('training_render.png', '图 2  每轮训练的真实输出（显卡、CUDA、5 轮 loss/accuracy、日志目录）')

h3('4.3 TensorBoard 曲线')
para('启动 TensorBoard 服务读取 runs/exp07_20261215_170203 日志，SCALARS 页面显示 Accuracy/test 稳步上升、Loss/train 稳步下降两条曲线，与每轮数值一致。')
add_shot('tensorboard_page.png', '图 3  TensorBoard SCALARS 页面的真实曲线（Accuracy/test 与 Loss/train）')
para('另外，从 TensorBoard event 文件读取真实标量后，用 matplotlib 绘制的曲线如下，便于在报告中直接查看数值变化。')
add_shot('tensorboard_curves.png', '图 4  由 event 文件真实数据绘制的 Loss/Accuracy 曲线')

# ============ 五、问题与解决 ============
h1('五、问题与解决')
para('本机 NVIDIA 驱动较新（CUDA UMD 13.4），但 PyTorch 稳定版官方提供的是 CUDA 12.1 构建。')
para('   解决：安装 torch 2.5.1+cu121，其 wheel 已内置所需 CUDA 运行时库，Windows 下无需另外安装 CUDA Toolkit，torch.cuda.is_available() 仍返回 True。', indent=True)
para('从官方 PyTorch 源下载 2.4 GB 的 torch wheel 速度很慢（约 0.4 MB/s）。')
para('   解决：改用上海交通大学 PyTorch wheel 镜像下载（约 14 MB/s），两分钟完成，并用 zipfile.testzip() 校验文件完整。', indent=True)
para('TensorBoard 2.22 版本不再接受 --no-browser 参数，服务无法启动。')
para('   解决：改用新语法 tensorboard serve --logdir runs --port 6006 --host 127.0.0.1，服务正常启动（HTTP 200）。', indent=True)
para('首次用 download=False 加载数据集时提示 Dataset not found，因为 gz 文件尚未解压。')
para('   解决：改为 download=True，torchvision 校验本地已有 gz 后直接解压，不重复下载，数据集成功加载。', indent=True)

# ============ 六、实验总结 ============
h1('六、实验总结')
para('本次实验在配有 NVIDIA RTX 4060 Laptop GPU 的电脑上，用 conda exp01 环境现场运行了 PDF 给出的唯一代码框：PyTorch 正确识别 CUDA 设备，加载 FashionMNIST 并用全连接网络训练 5 个 epoch。训练损失由 0.6778 降到 0.3640，测试准确率由 81.65% 提升到 85.81%， loss 单调下降、accuracy 单调上升，训练过程正常收敛。')
para('通过 SummaryWriter 记录了 Loss/train 与 Accuracy/test，在 TensorBoard SCALARS 页面查看到了两条真实曲线，并用 event 文件数据绘制了备份曲线。实验让我熟悉了 PyTorch + CUDA 的环境核对、FashionMNIST 数据加载、DataLoader 小批量训练以及 TensorBoard 标量可视化的完整流程。按要求未提交 ipynb 文件，现场核对材料为运行脚本、环境自检、训练输出与曲线截图。')

doc.save(OUT)
print('SAVED', OUT, os.path.getsize(OUT), 'bytes')
print('paragraphs', len(doc.paragraphs), 'tables', len(doc.tables), 'inline_shapes', len(doc.inline_shapes))
