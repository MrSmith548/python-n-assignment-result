# HW06 & EXP06

课程作业 6 的提交仓库，包含两个已运行并保留输出的 Jupyter Notebook。

- **HW06**：SQL 数据库作业（`HW06/`）—— sqlite3 创建 big10.db 并更正年份；基于 Chinook 数据库完成表格统计与三个查询函数，每题带测试用例。
- **EXP06**：Numba CUDA 图像卷积性能比较实验（`EXP06/`）—— 同一张灰度图在 CPU（`@njit(parallel=True)`）与 GPU（`@cuda.jit`）上做 3x3 卷积，比较不同尺寸的耗时并核对结果一致。

## 环境

- Python 3.13 (Anaconda)，numpy / scipy / matplotlib / pandas / opencv / numba
- EXP06 使用 NVIDIA RTX 4060（驱动 13.4，计算能力 8.9）运行
- EXP06 的 Notebook 首个代码框会自动配置 pip 安装的 CUDA 编译组件，无需手动设置环境变量

## 运行

按顺序运行 Notebook 的全部代码框即可。HW06 依赖同目录下的 `Chinook_Sqlite.sqlite`；运行后会生成 `big10.db`（仓库中已附带运行后的版本）。
