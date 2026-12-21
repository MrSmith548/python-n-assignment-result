from datetime import datetime
import torch
from torch import nn
from torch.utils.data import DataLoader
from torch.utils.tensorboard import SummaryWriter
from torchvision import datasets, transforms

assert torch.cuda.is_available(), "当前 Python 环境无法使用 CUDA GPU"
device = torch.device("cuda")
print("显卡： ", torch.cuda.get_device_name(0))
print("PyTorch 使用的 CUDA 版本： ", torch.version.cuda)

train_data = datasets.FashionMNIST(
    root="data", train=True, download=True, transform=transforms.ToTensor()
)
test_data = datasets.FashionMNIST(
    root="data", train=False, download=True, transform=transforms.ToTensor()
)

train_loader = DataLoader(train_data, batch_size=256, shuffle=True)
test_loader = DataLoader(test_data, batch_size=512)

model = nn.Sequential(
    nn.Flatten(), nn.Linear(28 * 28, 128), nn.ReLU(), nn.Linear(128, 10)
).to(device)

loss_fn = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

log_dir = "runs/exp07_" + datetime.now().strftime("%Y%m%d_%H%M%S")
writer = SummaryWriter(log_dir)

for epoch in range(1, 6):
    model.train()
    loss_sum = 0.0
    # 训练循环（这里必须缩进！）
    for images, labels in train_loader:
        images, labels = images.to(device), labels.to(device)
        optimizer.zero_grad()
        loss = loss_fn(model(images), labels)
        loss.backward()
        optimizer.step()
        loss_sum += loss.item() * images.size(0)
    train_loss = loss_sum / len(train_data)

    model.eval()
    correct = 0
    with torch.no_grad():
        # 测试循环（这里也要缩进！）
        for images, labels in test_loader:
            images, labels = images.to(device), labels.to(device)
            predictions = model(images).argmax(dim=1)
            correct += (predictions == labels).sum().item()
    test_accuracy = correct / len(test_data)

    writer.add_scalar("Loss/train", train_loss, epoch)
    writer.add_scalar("Accuracy/test", test_accuracy, epoch)
    writer.flush()
    print(f"Epoch {epoch}: train loss={train_loss:.4f}, test accuracy={test_accuracy:.2%}")

writer.close()
print("TensorBoard 日志目录： ", log_dir)
