# EXP08 —— PySpark 集群节点检查

学号：20244081132　姓名：唐林

## 任务要求
在 Spark Standalone 集群（1 个 Driver + 2 个 Worker）上运行检查代码，连接
`spark://spark-master:7077`，轮询等待 2 个 Executor 注册，打印 Driver 与 Executor 信息。
不交 ipynb。老师现场核对输出里的 **两个 Executor、一个 Driver 及主机地址**。

## 目录内容
| 文件 | 说明 |
|---|---|
| `exp08_check.py` | 现场检查代码（与 PDF 代码框一致） |
| `运行结果.txt` | 真实运行输出（2 Executor + 1 Driver，断言全通过） |
| `shots/spark_master_ui_final.png` | Spark Master UI 截图（Alive Workers: 2，CheckWorkerCount FINISHED） |
| `shots/exp08_run_output.txt` | 原始终端输出 |

## 运行环境
Spark 3.5.1 Standalone（1 Master + 2 Worker，本机），Python 3 + pyspark/findspark/requests，
主机 `spark-master` 解析到 127.0.0.1。真实运行显示：

```
Cluster Information:
- Number of executors (不含 Driver): 2
- Executor/Driver 记录总数: 3
Executor 0: ID=1, Active=True, Cores=2
Executor 1: ID=0, Active=True, Cores=2
Driver: Cores=0
```

两条断言（恰好 2 个 Executor、1 个 Driver）均通过。
