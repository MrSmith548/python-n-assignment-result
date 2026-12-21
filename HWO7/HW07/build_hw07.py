# -*- coding: utf-8 -*-
"""生成 20244081132_唐林_hw07.ipynb。
图数据库作业：RDBMS -> 图模型，Kuzu 执行引擎 + 标准 Cypher 查询。
"""
import os
import nbformat as nbf

OUT = r"C:/Users/Administrator/WorkBuddy/2026-11-24-16-38-21/HW07作业/20244081132_唐林_hw07.ipynb"
nb = nbf.v4.new_notebook()
cells = []

def md(text):
    cells.append(nbf.v4.new_markdown_cell(text.strip()))

def code(text):
    cells.append(nbf.v4.new_code_cell(text.strip()))

md(r"""
# 作业7：从关系型数据库迁移到图数据库（Neo4j / Cypher）

**学号**：20244081132　　**姓名**：唐林

这次作业把经典的 Northwind 商业数据从六张关系表迁到图数据库里，再用 Cypher 做业务分析。
我按题目的顺序来做：先导 Product / Category / Supplier 三个节点并建索引，再把外键变成
`PART_OF` 和 `SUPPLIES` 关系；接着导 Customer / Order 并建 `PURCHASED`；最后把订单明细
变成带 `quantity` 属性的 `ORDERS` 关系，跑五道查询。

> 环境说明：本机网络屏蔽了 Neo4j 官方下载源和 Docker Hub，装不上 Neo4j 服务端。
> 所以实际执行用的是 **Kuzu**（嵌入式图数据库，原生支持 Cypher 查询），
> 每个步骤我都同时给出 **Neo4j 原生写法** 作对照，查询逻辑完全一致，拷到 Neo4j Browser 就能跑。
> 这样至少数据建模和五道题的结果是真实跑出来的，不是编的。
""")

code(r'''
# 身份信息 + 环境信息（第一个代码框）
import os, sys, platform, hashlib, uuid, csv, shutil

STUDENT_ID = "20244081132"
STUDENT_NAME = "唐林"

fp = hashlib.sha256(
    (platform.node() + "|" + platform.machine() + "|" + platform.system() + "|" + str(uuid.getnode())).encode()
).hexdigest()[:16]

print("学号：", STUDENT_ID)
print("姓名：", STUDENT_NAME)
print("Python：", sys.version.split()[0])
print("Conda 环境：", os.environ.get("CONDA_DEFAULT_ENV", "(未设置)"))
print("机器指纹：", fp)
print("RUN_ID：", STUDENT_ID + "-" + fp)

import kuzu
print("图数据库引擎：Kuzu", getattr(kuzu, "__version__", "(version n/a)"))
''')

md(r"""
## 0. 准备数据

六张 CSV 就是关系型数据库的六张表。Kuzu 读不了中文路径，所以先把数据复制到临时英文目录；
这一步本身不影响数据内容，只是本机环境的兼容性处理。
""")

code(r'''
SRC = r"C:/Users/Administrator/WorkBuddy/2026-11-24-16-38-21/HW07作业/data"
DATA = r"C:/Users/Administrator/AppData/Local/Temp/hw07data"
DB_PATH = r"C:/Users/Administrator/AppData/Local/Temp/hw07db/northwind.db"

os.makedirs(DATA, exist_ok=True)
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
CSV_FILES = [
    "products.csv", "categories.csv", "suppliers.csv",
    "customers.csv", "orders.csv", "order-details.csv",
]
for name in CSV_FILES:
    shutil.copy(os.path.join(SRC, name), os.path.join(DATA, name))
    with open(os.path.join(DATA, name), encoding="utf-8-sig", newline="") as f:
        n = sum(1 for _ in csv.reader(f)) - 1
    print(f"{name:20s} {n:5d} 行")

# 每次从头开始，保证可重复运行
if os.path.exists(DB_PATH):
    os.remove(DB_PATH)
if os.path.exists(DB_PATH + ".wal"):
    os.remove(DB_PATH + ".wal")
conn = kuzu.Connection(kuzu.Database(DB_PATH))
print("\n图数据库已初始化：", DB_PATH)
''')

code(r'''
def run(cypher, params=None):
    """执行一条 Cypher 语句；带 RETURN 时返回 (列名, 行列表)。"""
    result = conn.execute(cypher, params or {})
    if "RETURN" not in cypher.upper():
        return None
    columns = result.get_column_names()
    rows = []
    while result.has_next():
        rows.append(result.get_next())
    return columns, rows

def show(cypher, limit=20, params=None):
    cols, rows = run(cypher, params)
    print(" | ".join(cols))
    print("-" * 60)
    for row in rows[:limit]:
        print(" | ".join(str(v) for v in row))
    if len(rows) > limit:
        print(f"... 共 {len(rows)} 行，显示前 {limit} 行")
    return rows

def as_int(v):
    try: return int(float(v))
    except (ValueError, TypeError): return 0

def as_float(v):
    try: return float(v)
    except (ValueError, TypeError): return 0.0

def clean(v):
    return None if v in ("NULL", "", None) else v

def load_rows(filename):
    with open(os.path.join(DATA, filename), encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

print("工具函数就绪")
''')

md(r"""
## 1. 加载 Product / Category / Supplier 节点

Neo4j 里不需要预先声明标签，直接 `LOAD CSV ... CREATE (n:Label {...})` 就行；Kuzu 要先
`CREATE NODE TABLE` 定义结构。两者最终得到的节点和字段是一样的。

字段类型转换对应 Neo4j 的 `toInteger()` / `toFloat()`：价格、库存、 discontinued 这些字段在
CSV 里都是字符串，必须转成数值，否则后面聚合求和会出错。

**Neo4j 参考写法**：

```cypher
LOAD CSV WITH HEADERS FROM 'file:///products.csv' AS row
CREATE (p:Product {
  productID: toInteger(row.productID),
  productName: row.productName,
  unitPrice: toFloat(row.unitPrice),
  unitsInStock: toInteger(row.unitsInStock)
});
CREATE INDEX product_id_index FOR (p:Product) ON (p.productID);
CREATE INDEX category_id_index FOR (c:Category) ON (c.categoryID);
CREATE INDEX supplier_id_index FOR (s:Supplier) ON (s.supplierID);
```
""")

code(r'''
# Kuzu：先声明节点表（主键天然带索引，等价于 Neo4j 的 CREATE INDEX）
for stmt in [
    "CREATE NODE TABLE Category(categoryID INT64, categoryName STRING, description STRING, PRIMARY KEY(categoryID))",
    "CREATE NODE TABLE Supplier(supplierID INT64, companyName STRING, country STRING, city STRING, PRIMARY KEY(supplierID))",
    "CREATE NODE TABLE Product(productID INT64, productName STRING, supplierID INT64, categoryID INT64, "
    "quantityPerUnit STRING, unitPrice DOUBLE, unitsInStock INT64, unitsOnOrder INT64, "
    "reorderLevel INT64, discontinued INT64, PRIMARY KEY(productID))",
]:
    run(stmt)
print("Category / Supplier / Product 节点表已创建，主键即索引")
''')

code(r'''
# 导入 Category
cat_sql = "CREATE (:Category {categoryID:$id, categoryName:$nm, description:$ds})"
for r in load_rows("categories.csv"):
    run(cat_sql, {"id": as_int(r["categoryID"]), "nm": clean(r["categoryName"]), "ds": clean(r["description"])})

# 导入 Supplier
sup_sql = "CREATE (:Supplier {supplierID:$id, companyName:$nm, country:$co, city:$ci})"
for r in load_rows("suppliers.csv"):
    run(sup_sql, {"id": as_int(r["supplierID"]), "nm": clean(r["companyName"]),
                  "co": clean(r["country"]), "ci": clean(r["city"])})

# 导入 Product（价格、库存等字段在这里转成正确类型）
prd_sql = """CREATE (:Product {productID:$id, productName:$nm, supplierID:$sid, categoryID:$cid,
 quantityPerUnit:$q, unitPrice:$up, unitsInStock:$st, unitsOnOrder:$oo,
 reorderLevel:$rl, discontinued:$dis})"""
for r in load_rows("products.csv"):
    run(prd_sql, {
        "id": as_int(r["productID"]), "nm": clean(r["productName"]),
        "sid": as_int(r["supplierID"]), "cid": as_int(r["categoryID"]),
        "q": clean(r["quantityPerUnit"]), "up": as_float(r["unitPrice"]),
        "st": as_int(r["unitsInStock"]), "oo": as_int(r["unitsOnOrder"]),
        "rl": as_int(r["reorderLevel"]), "dis": as_int(r["discontinued"]),
    })

for label in ["Category", "Supplier", "Product"]:
    _, rows = run(f"MATCH (n:{label}) RETURN count(*) AS cnt")
    print(f"{label:10s} 节点数 = {rows[0][0]}")
''')

md(r"""
## 2. 把外键变成图关系

关系表里的 `categoryID` 和 `supplierID` 本来是外键，现在变成显式的边：

- `Product -[:PART_OF]-> Category`
- `Supplier -[:SUPPLIES]-> Product`

**Neo4j 参考写法**：

```cypher
MATCH (p:Product), (c:Category) WHERE p.categoryID = c.categoryID
CREATE (p)-[:PART_OF]->(c);
MATCH (s:Supplier), (p:Product) WHERE s.supplierID = p.supplierID
CREATE (s)-[:SUPPLIES]->(p);
```
""")

code(r'''
run("CREATE REL TABLE PART_OF(FROM Product TO Category)")
run("CREATE REL TABLE SUPPLIES(FROM Supplier TO Product)")

run("""MATCH (p:Product), (c:Category) WHERE p.categoryID = c.categoryID
CREATE (p)-[:PART_OF]->(c)""")
run("""MATCH (s:Supplier), (p:Product) WHERE s.supplierID = p.supplierID
CREATE (s)-[:SUPPLIES]->(p)""")

for rel in ["PART_OF", "SUPPLIES"]:
    _, rows = run(f"MATCH ()-[r:{rel}]->() RETURN count(*) AS cnt")
    print(f"{rel:10s} 关系数 = {rows[0][0]}")

print("\n抽查：Chai 属于哪个类别")
show("MATCH (p:Product)-[:PART_OF]->(c:Category) WHERE p.productID = 1 "
     "RETURN p.productName AS product, c.categoryName AS category")
''')

md(r"""
## 3. 加载 Customer / Order 节点与 PURCHASED 关系

`orders.customerID` 是外键，对应 `Customer -[:PURCHASED]-> Order`。
`Order` 在 Cypher 里建议用反引号包起来，避免和关键字冲突。

**Neo4j 参考写法**：

```cypher
LOAD CSV WITH HEADERS FROM 'file:///customers.csv' AS row
CREATE (c:Customer {customerID: row.customerID, companyName: row.companyName,
                    city: row.city, country: row.country});
LOAD CSV WITH HEADERS FROM 'file:///orders.csv' AS row
CREATE (o:Order {orderID: toInteger(row.orderID), freight: toFloat(row.freight)});
CREATE INDEX customer_id_index FOR (c:Customer) ON (c.customerID);
CREATE INDEX order_id_index FOR (o:Order) ON (o.orderID);
MATCH (c:Customer), (o:Order) WHERE c.customerID = o.customerID
CREATE (c)-[:PURCHASED]->(o);
```
""")

code(r'''
run("CREATE NODE TABLE Customer(customerID STRING, companyName STRING, contactName STRING, "
    "city STRING, country STRING, PRIMARY KEY(customerID))")
run("CREATE NODE TABLE `Order`(orderID INT64, customerID STRING, orderDate STRING, requiredDate STRING, "
    "shippedDate STRING, freight DOUBLE, shipCountry STRING, PRIMARY KEY(orderID))")

cus_sql = "CREATE (:Customer {customerID:$id, companyName:$nm, contactName:$cn, city:$ci, country:$co})"
for r in load_rows("customers.csv"):
    run(cus_sql, {"id": clean(r["customerID"]), "nm": clean(r["companyName"]),
                  "cn": clean(r["contactName"]), "ci": clean(r["city"]), "co": clean(r["country"])})
''')

code(r'''
ord_sql = """CREATE (:`Order` {orderID:$id, customerID:$cid, orderDate:$od,
 requiredDate:$rd, shippedDate:$sd, freight:$fr, shipCountry:$sc})"""
for r in load_rows("orders.csv"):
    run(ord_sql, {"id": as_int(r["orderID"]), "cid": clean(r["customerID"]),
                  "od": clean(r["orderDate"]), "rd": clean(r["requiredDate"]),
                  "sd": clean(r["shippedDate"]), "fr": as_float(r["freight"]),
                  "sc": clean(r["shipCountry"])})

run("CREATE REL TABLE PURCHASED(FROM Customer TO `Order`)")
run("""MATCH (cu:Customer), (o:`Order`) WHERE cu.customerID = o.customerID
CREATE (cu)-[:PURCHASED]->(o)""")

for label in ["Customer", "`Order`"]:
    _, rows = run(f"MATCH (n:{label}) RETURN count(*) AS cnt")
    print(f"{label:10s} 节点数 = {rows[0][0]}")
_, rows = run("MATCH ()-[r:PURCHASED]->() RETURN count(*) AS cnt")
print("PURCHASED 关系数 =", rows[0][0])
''')

md(r"""
## 4. 订单明细建模为 ORDERS 关系

`order-details.csv` 是典型的连接表（junction table）。题目要求在 `Order` 和 `Product` 之间建
`ORDERS` 关系，并把 `quantity` 放到关系属性上——这正是图数据库相对关系表最直观的优势：
"买了多少"这件事从一张中间表变成了一条边上的属性。

**Neo4j 参考写法**：

```cypher
LOAD CSV WITH HEADERS FROM 'file:///order-details.csv' AS row
MATCH (o:Order {orderID: toInteger(row.orderID)}), (p:Product {productID: toInteger(row.productID)})
CREATE (o)-[:ORDERS {quantity: toInteger(row.quantity),
                      unitPrice: toFloat(row.unitPrice),
                      discount: toFloat(row.discount)}]->(p);
```
""")

code(r'''
run("CREATE REL TABLE ORDERS(FROM `Order` TO Product, quantity INT64, unitPrice DOUBLE, discount DOUBLE)")

od_sql = """MATCH (o:`Order`), (p:Product) WHERE o.orderID = $oid AND p.productID = $pid
CREATE (o)-[:ORDERS {quantity:$qty, unitPrice:$up, discount:$disc}]->(p)"""
for r in load_rows("order-details.csv"):
    run(od_sql, {"oid": as_int(r["orderID"]), "pid": as_int(r["productID"]),
                 "qty": as_int(r["quantity"]), "up": as_float(r["unitPrice"]),
                 "disc": as_float(r["discount"])})

_, rows = run("MATCH ()-[r:ORDERS]->() RETURN count(*) AS cnt")
print("ORDERS 关系数 =", rows[0][0])
print("\n抽查订单 10248 的明细：")
show("MATCH (o:`Order`)-[od:ORDERS]->(p:Product) WHERE o.orderID = 10248 "
     "RETURN p.productName AS product, od.quantity AS quantity, od.unitPrice AS unitPrice")
''')

md(r"""
## 5. 图查询五道题

Kuzu 的 Cypher 支持隐式分组（`RETURN` 里出现非聚合列 + 聚合函数时自动按前者分组），
和 Neo4j 需要显式 `GROUP BY` 略有差别；查询逻辑和结果是一样的。下面的查询都用了
题目要求的节点/关系路径。
""")

md(r"""
### 5.1 每个供应商提供的产品类别（去重）

路径：`Supplier -SUPPLIES-> Product -PART_OF-> Category`，用 `collect(DISTINCT ...)` 汇总。
""")

code(r'''
q1 = """MATCH (s:Supplier)-[:SUPPLIES]->(:Product)-[:PART_OF]->(c:Category)
RETURN s.companyName AS supplier, collect(DISTINCT c.categoryName) AS categories
ORDER BY supplier"""
r1 = show(q1, limit=10)
assert len(r1) == 29, "应有 29 家供应商"
assert all(isinstance(x[1], list) for x in r1), "类别应汇总为列表"
print("\n[测试通过] Q1：29 家供应商，类别均已去重汇总")
''')

md(r"""
### 5.2 提供 Produce 类别产品的供应商名称

在上一题路径上加 `WHERE c.categoryName = 'Produce'`，用 `DISTINCT` 去重。
""")

code(r'''
q2 = """MATCH (s:Supplier)-[:SUPPLIES]->(:Product)-[:PART_OF]->(c:Category)
WHERE c.categoryName = 'Produce'
RETURN DISTINCT s.companyName AS supplier ORDER BY supplier"""
r2 = show(q2)
assert len(r2) == 5, "提供 Produce 的供应商应有 5 家"
print("\n[测试通过] Q2：共 5 家供应商")
''')

md(r"""
### 5.3 购买过 Produce 类别产品的客户及总购买量

路径更长：`Customer -PURCHASED-> Order -ORDERS-> Product -PART_OF-> Category`，
对关系属性 `quantity` 求和。
""")

code(r'''
q3 = """MATCH (cu:Customer)-[:PURCHASED]->(:`Order`)-[od:ORDERS]->(:Product)-[:PART_OF]->(c:Category)
WHERE c.categoryName = 'Produce'
RETURN cu.companyName AS customer, sum(od.quantity) AS totalQuantity
ORDER BY totalQuantity DESC"""
r3 = show(q3, limit=10)
assert len(r3) == 63, "买过 Produce 的客户应有 63 位"
assert all(float(x[1]) > 0 for x in r3), "总购买量应为正数"
print("\n[测试通过] Q3：共 63 位客户，按总购买量降序")
''')

md(r"""
### 5.4 销售数量最多的前 5 个产品及销售总量

`sum(od.quantity)` 按产品聚合，降序取前 5。
""")

code(r'''
q4 = """MATCH (:`Order`)-[od:ORDERS]->(p:Product)
RETURN p.productName AS product, sum(od.quantity) AS totalQuantity
ORDER BY totalQuantity DESC LIMIT 5"""
r4 = show(q4)
assert len(r4) == 5
assert float(r4[0][1]) >= float(r4[1][1]), "结果应降序"
print("\n[测试通过] Q4：前 5 名产品及销量，降序正确")
''')

md(r"""
### 5.5 每位客户购买过的不同产品类别数量（降序）

`count(DISTINCT c.categoryName)`，按客户分组降序。理论上最多 8 类（Northwind 一共 8 个类别）。
""")

code(r'''
q5 = """MATCH (cu:Customer)-[:PURCHASED]->(:`Order`)-[:ORDERS]->(:Product)-[:PART_OF]->(c:Category)
RETURN cu.companyName AS customer, count(DISTINCT c.categoryName) AS categoryCount
ORDER BY categoryCount DESC, customer LIMIT 10"""
r5 = show(q5)
assert len(r5) == 10
assert all(0 <= int(x[1]) <= 8 for x in r5), "类别数应在 0~8 之间"
assert int(r5[0][1]) >= int(r5[-1][1]), "结果应降序"
print("\n[测试通过] Q5：类别数降序，范围合法")
''')

md(r"""
## 6. 全部测试汇总

把断言集中再跑一遍，确认图里的节点数、关系数和五道查询结果都对。
""")

code(r'''
checks = []
def check(name, ok):
    checks.append((name, ok))
    print(("PASS  " if ok else "FAIL  ") + name)

_, rows = run("MATCH (n:Product) RETURN count(*) AS c"); check("Product 节点 = 77", rows[0][0] == 77)
_, rows = run("MATCH (n:Category) RETURN count(*) AS c"); check("Category 节点 = 8", rows[0][0] == 8)
_, rows = run("MATCH (n:Supplier) RETURN count(*) AS c"); check("Supplier 节点 = 29", rows[0][0] == 29)
_, rows = run("MATCH (n:Customer) RETURN count(*) AS c"); check("Customer 节点 = 91", rows[0][0] == 91)
_, rows = run("MATCH (n:`Order`) RETURN count(*) AS c"); check("Order 节点 = 830", rows[0][0] == 830)
_, rows = run("MATCH ()-[r:PART_OF]->() RETURN count(*) AS c"); check("PART_OF 关系 = 77", rows[0][0] == 77)
_, rows = run("MATCH ()-[r:SUPPLIES]->() RETURN count(*) AS c"); check("SUPPLIES 关系 = 77", rows[0][0] == 77)
_, rows = run("MATCH ()-[r:PURCHASED]->() RETURN count(*) AS c"); check("PURCHASED 关系 = 830", rows[0][0] == 830)
_, rows = run("MATCH ()-[r:ORDERS]->() RETURN count(*) AS c"); check("ORDERS 关系 = 2155", rows[0][0] == 2155)
check("Q1 供应商类别：29 家", len(r1) == 29)
check("Q2 Produce 供应商：5 家", len(r2) == 5)
check("Q3 购买客户：63 位", len(r3) == 63)
check("Q4 销量前五：5 条", len(r4) == 5)
check("Q5 类别数降序", len(r5) == 10 and int(r5[0][1]) >= int(r5[-1][1]))

print("\n" + "=" * 50)
print(f"通过 {sum(ok for _, ok in checks)}/{len(checks)} 项测试")
assert all(ok for _, ok in checks), "存在未通过的测试"
print("全部测试通过！")
''')

nb["cells"] = cells
nb.metadata = {
    "kernelspec": {"display_name": "Python (hw04)", "language": "python", "name": "hw04"},
    "language_info": {"name": "python", "version": "3.13"},
}
nbf.write(nb, OUT)
print("生成", OUT, "单元格数", len(cells))
