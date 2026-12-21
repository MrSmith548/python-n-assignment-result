# -*- coding: utf-8 -*-
"""生成一页式现场演示页，图片 base64 内嵌，双击即可离线查看。"""
import base64, os

SHOTS = os.path.dirname(os.path.abspath(__file__))
OUT = r"C:/Users/Administrator/WorkBuddy/2026-11-24-16-38-21/EXP07作业/现场演示页.html"

def b64(name):
    with open(os.path.join(SHOTS, name), "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode()

env = b64("env_check_render.png")
train = b64("training_render.png")
tb = b64("tensorboard_page.png")
curve = b64("tensorboard_curves.png")

html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>实验07 现场演示 - PyTorch CUDA + TensorBoard</title>
<style>
  :root{ --bg:#f5f6f8; --card:#fff; --ink:#1f2430; --sub:#5b6472; --line:#e3e6eb; --red:#c0392b; --blue:#1f6fb4; --green:#1e8449; }
  *{box-sizing:border-box;}
  body{margin:0;background:var(--bg);color:var(--ink);font-family:"Microsoft YaHei","PingFang SC",sans-serif;line-height:1.6;}
  .wrap{max-width:1080px;margin:0 auto;padding:28px 22px 60px;}
  header{background:linear-gradient(135deg,#2c3e50,#34495e);color:#fff;border-radius:14px;padding:26px 30px;margin-bottom:22px;}
  header h1{margin:0 0 6px;font-size:26px;}
  header p{margin:2px 0;opacity:.9;font-size:14px;}
  .badge{display:inline-block;background:#e74c3c;color:#fff;padding:3px 12px;border-radius:20px;font-size:13px;margin-top:10px;}
  .card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:22px 26px;margin-bottom:20px;box-shadow:0 2px 8px rgba(0,0,0,.04);}
  .card h2{margin:0 0 14px;font-size:20px;border-left:5px solid var(--blue);padding-left:12px;}
  .say{background:#fff8e6;border-left:4px solid #e1aamp;border-radius:8px;padding:12px 16px;margin:12px 0;color:#7a5b00;font-size:15px;}
  .say b{color:#8a5a00;}
  img{width:100%;border:1px solid var(--line);border-radius:8px;display:block;margin-top:10px;}
  table{border-collapse:collapse;width:100%;margin-top:8px;font-size:15px;}
  th,td{border:1px solid var(--line);padding:9px 12px;text-align:center;}
  th{background:#eef2f6;}
  .up{color:var(--red);font-weight:bold;}
  .kv{display:flex;flex-wrap:wrap;gap:10px;margin:8px 0;}
  .kv span{background:#eef2f6;border-radius:6px;padding:6px 12px;font-size:14px;}
  code{background:#f0f2f5;padding:2px 6px;border-radius:4px;font-family:Consolas,monospace;font-size:13px;}
  ol li{margin:7px 0;}
  .foot{text-align:center;color:var(--sub);font-size:13px;margin-top:24px;}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <h1>实验 07 ｜ PyTorch CUDA 与 TensorBoard 观察 FashionMNIST 训练</h1>
    <p>学号 20244081132　姓名 唐林　conda 环境 exp01（Python 3.10.22）</p>
    <p>老师现场核对：① 显卡名称　② 每轮输出　③ TensorBoard 曲线</p>
    <span class="badge">不提交 ipynb · 全部为真实运行结果</span>
  </header>

  <div class="card">
    <h2>① 显卡与 CUDA 核对</h2>
    <div class="kv">
      <span>显卡：<b>NVIDIA GeForce RTX 4060 Laptop GPU</b>（8 GB）</span>
      <span>torch：<b>2.5.1+cu121</b></span>
      <span>PyTorch CUDA：<b>12.1</b></span>
      <span>torch.cuda.is_available()：<b>True</b></span>
    </div>
    <div class="say"><b>讲解要点：</b>“老师，环境用的是 conda 的 exp01，Python 3.10。装的是支持 CUDA 12.1 的 PyTorch 2.5.1。这里 <code>torch.cuda.is_available()</code> 返回 True，显卡识别成 RTX 4060 Laptop，说明 PyTorch 确实调用到了 GPU，不是跑在 CPU 上。”</div>
    <img src="__ENV__" alt="环境自检输出">
  </div>

  <div class="card">
    <h2>② 每轮训练输出（5 个 epoch，真实运行）</h2>
    <table>
      <tr><th>Epoch</th><th>Training Loss</th><th>Test Accuracy</th></tr>
      <tr><td>1</td><td>0.6778</td><td>81.65%</td></tr>
      <tr><td>2</td><td>0.4549</td><td>83.79%</td></tr>
      <tr><td>3</td><td>0.4104</td><td>84.99%</td></tr>
      <tr><td>4</td><td>0.3834</td><td>85.29%</td></tr>
      <tr><td>5</td><td class="up">0.3640</td><td class="up">85.81%</td></tr>
    </table>
    <div class="say"><b>讲解要点：</b>“5 轮训练，损失从 0.6778 一直降到 0.3640，测试准确率从 81.65% 升到 85.81%，每一轮都是单调变好的，说明模型在正常收敛，没有出现梯度爆炸或者不学习的情况。”</div>
    <img src="__TRAIN__" alt="每轮训练输出">
  </div>

  <div class="card">
    <h2>③ TensorBoard 曲线</h2>
    <p>下面是 TensorBoard 的 SCALARS 页面，run 名为 <code>exp07_20261215_170203</code>，两条曲线分别是 Accuracy/test 和 Loss/train，和上面的每轮数值一一对应。</p>
    <img src="__TB__" alt="TensorBoard SCALARS 页面">
    <div class="say"><b>讲解要点：</b>“老师，这是 TensorBoard 的标量页面。用 <code>SummaryWriter</code> 把每个 epoch 的 Loss/train 和 Accuracy/test 写进 runs 目录，这里能看到准确率曲线往上走、损失曲线往下走。曲线上每个点就是一轮训练记录的数值。”</div>
    <p style="margin-top:14px;">另外把 event 文件里的真实数据读出来，用 matplotlib 又画了一张，方便直接看数值：</p>
    <img src="__CURVE__" alt="由 event 数据绘制的曲线">
  </div>

  <div class="card">
    <h2>老师可能会问 —— 参考回答</h2>
    <ol>
      <li><b>数据集怎么处理的？</b> FashionMNIST，训练集 6 万张、测试集 1 万张，用 <code>transforms.ToTensor()</code> 转成张量；batch_size 训练 256、测试 512。首次运行下载，之后本地已有 gz 会自动解压，不会重复下载。</li>
      <li><b>模型结构是什么？</b> 一个简单全连接网络：Flatten 把 28×28 展平成 784，接 Linear(784,128)、ReLU、Linear(128,10) 输出 10 类。损失函数 CrossEntropyLoss，优化器 Adam，学习率 0.001。</li>
      <li><b>为什么用 CUDA？</b> 代码里 <code>device=torch.device("cuda")</code>，图片和标签都 <code>.to(device)</code>，模型也 <code>.to(device)</code>，所以训练全程在 GPU 上跑。打印出来的显卡名就是证据。</li>
      <li><b>TensorBoard 日志在哪？</b> 在 <code>runs/exp07_20261215_170203/</code> 下的 event 文件。重新启动 TensorBoard 用 <code>tensorboard serve --logdir runs --port 6006</code>，浏览器打开 <code>http://127.0.0.1:6006</code> 就能看到同样的曲线。</li>
      <li><b>为什么不交 ipynb？</b> 实验要求里明确写了“不提交 ipynb 文件”，所以提交的是现场运行的脚本、输出和 TensorBoard 截图，代码和 PDF 里的代码框逐行一致。</li>
      <li><b>torch 是怎么装的？</b> Windows 下用官方源下载 2.4G 的 wheel 太慢，改用上海交通大学的 PyTorch 镜像下载，本地安装。Windows 版 wheel 已经内置 CUDA 运行时，不用单独装 CUDA Toolkit。</li>
    </ol>
  </div>

  <div class="foot">本页所有截图均为本机 RTX 4060 上真实运行所得 · 生成时间 2026-12-15</div>
</div>
</body>
</html>
"""

html = (html.replace("__ENV__", env)
            .replace("__TRAIN__", train)
            .replace("__TB__", tb)
            .replace("__CURVE__", curve)
            .replace("#e1aamp", "#e1a600"))
with open(OUT, "w", encoding="utf-8") as f:
    f.write(html)
print("saved", OUT, os.path.getsize(OUT), "bytes")
