# 实验08：PySpark 集群节点检查（现场检查代码）
# 学号：20244081132  姓名：唐林
# 说明：本脚本正文与 PDF 代码框完全一致；本机用 Spark Standalone
#       （master + 2 worker）复现开发容器内的同等集群环境。

import findspark
findspark.init()

import time
import requests
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .master("spark://spark-master:7077") \
    .appName("CheckWorkerCount") \
    .getOrCreate()

sc = spark.sparkContext

def wait_for_executors(expected=2, timeout=60, interval=2):
    """轮询等待 Executor 注册完成，返回 /executors 接口的原始列表"""
    ui_url = sc.uiWebUrl
    app_id = sc.applicationId
    url = f"{ui_url}/api/v1/applications/{app_id}/executors"

    start = time.time()
    last_result = []
    while time.time() - start < timeout:
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                last_result = response.json()
            workers = [e for e in last_result if e.get("id") != "driver"]
            print(f"[等待中] 已注册 Executor 数: {len(workers)} / 期望: {expected}")
            if len(workers) >= expected:
                return last_result
        except Exception as e:
            print(f"[等待中] 请求异常: {e}")
        time.sleep(interval)

    print(f"[超时] 等待 {timeout}s 后仍未达到 {expected} 个 Executor，返回当前结果")
    return last_result

def get_cluster_info(executors):
    """根据 /executors 返回列表打印集群信息"""
    driver = [e for e in executors if e.get("id") == "driver"]
    workers = [e for e in executors if e.get("id") != "driver"]

    print("\nCluster Information:")
    print(f"- Number of executors (不含 Driver): {len(workers)}")
    print(f"- Executor/Driver 记录总数: {len(executors)}")

    for idx, executor in enumerate(workers):
        print(f"\nExecutor {idx}:")
        print(f"- ID: {executor.get('id')}")
        print(f"- Host: {executor.get('hostPort')}")
        print(f"- Active: {executor.get('isActive')}")
        print(f"- Memory Used: {executor.get('memoryUsed')} / {executor.get('maxMemory')}")
        print(f"- Cores: {executor.get('totalCores')}")

    if driver:
        d = driver[0]
        print(f"\nDriver:")
        print(f"- Host: {d.get('hostPort')}")
        print(f"- Cores: {d.get('totalCores')}")

# 等待 Executor 注册完成后再查询
executors = wait_for_executors(expected=2, timeout=60, interval=2)
get_cluster_info(executors)
assert sum(e.get("id") != "driver" for e in executors) == 2, "未检测到恰好两个 Executor"
assert sum(e.get("id") == "driver" for e in executors) == 1, "未检测到一个 Driver"

spark.stop()
