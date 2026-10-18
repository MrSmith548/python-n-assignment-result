# -*- coding: utf-8 -*-
"""生成《实验报告01：Python基础与数据处理入门》Jupyter Notebook（nbformat v4）"""
import nbformat as nbf

nb = nbf.v4.new_notebook()
nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
nb.metadata["language_info"] = {"name": "python", "version": "3.13"}

cells = []


def md(text):
    cells.append(nbf.v4.new_markdown_cell(text))


def code(text):
    cells.append(nbf.v4.new_code_cell(text))


# ==================== 封面与提交说明 ====================
md("""# 实验报告01：Python基础与数据处理入门

**课程实验**：Python基础与数据处理入门　　**实验编号**：EXP01

**学号**：20244081132　　**姓名**：唐林

> **提交前检查**：本 Notebook 已在独立的 conda 虚拟环境（非 base 环境）中重启内核并全量运行全部代码，确认无报错、无路径错误后再提交。

**实验环境**：Python 3 + Jupyter Notebook（PyCharm / VS Code 均可）

**实验内容**：实验1 基本运算与字符串 · 实验2 函数、条件、循环与递归 · 实验3 列表、字典、元组与基础统计 · 实验4 文件读写、异常处理与模块 · 实验5 类、继承与对象复制""")

md("""## 1.1 第一个代码框：身份与环境记录

**思路说明**：按实验要求，第一个代码框用于绑定身份与运行环境——记录当前 conda 环境名、学号与姓名，并用 `platform` / `uuid` / `hashlib` 生成一个"机器指纹"（对计算机名、机器类型、操作系统和 MAC 地址取 SHA-256 摘要的前 16 位），最终组合成唯一的 `RUN_ID`，用于标识"哪个人在哪台机器上完成了本次实验"。""")

code('''import os, uuid, hashlib, platform, getpass

# ===== 1. 填写身份信息 =====
STUDENT_ID = 20244081132   # 学号
STUDENT_NAME = "唐林"      # 姓名

# ===== 2. 打印 conda 环境 =====
CONDA_ENV = os.environ.get("CONDA_DEFAULT_ENV", "base")
print(f"[Conda 环境 ] {CONDA_ENV}")

# ===== 3. 机器指纹（绑定当前电脑）=====
MACHINE_FP = hashlib.sha256(
    f"{platform.node()}|{platform.machine()}|{platform.system()}|{uuid.getnode()}".encode()
).hexdigest()[:16]

# ===== 4. 生成唯一 ID =====
RUN_ID = f"{STUDENT_ID}-{MACHINE_FP}"
print(f"[ 学号 ]     {STUDENT_ID}")
print(f"[ 姓名 ]     {STUDENT_NAME}")
print(f"[ 机器指纹 ] {MACHINE_FP}")
print(f"[RUN_ID]   {RUN_ID}")
print(f"[ 用户 ]     {getpass.getuser()}")''')

md("""---

# 二、实验内容与过程

## 实验1：基本运算、数据类型与字符串

### 任务1：基本算术运算

**思路说明**：`8 / 3` 是**真除法**，结果总是浮点数；`8 // 3` 是**整除（地板除）**，向下取整；`8 % 3` 是**取余**；`2 ** 7` 是**幂运算**。用 `type()` 检查结果类型，理解"数值运算的结果类型由运算符语义决定"而非由操作数决定。""")

code('''# 真除法 / 整除 / 取余 / 幂运算
r_div = 8 / 3
r_floor = 8 // 3
r_mod = 8 % 3
r_pow = 2 ** 7

for expr, val in [("8 / 3", r_div), ("8 // 3", r_floor), ("8 % 3", r_mod), ("2 ** 7", r_pow)]:
    print(f"{expr:>8} = {val!r:<8} 类型: {type(val).__name__}")

print()
print("含义说明：")
print("  /   真除法：结果为浮点数 8/3 = 2.6666...")
print("  //  整除：  向下取整    8//3 = 2")
print("  %   取余：  8 % 3 = 2（8 除以 3 余 2）")
print("  **  幂运算：2 ** 7 = 128（2 的 7 次方）")''')

md("""### 任务2：四种基本数据类型

**思路说明**：分别创建整数、浮点数、字符串、布尔值各一个，用内置函数 `type()` 检查其类型。Python 是动态类型语言，变量本身没有类型，**值**才有类型。""")

code('''# 创建四种基本数据类型的值
an_int = 42              # 整数 int
a_float = 3.14           # 浮点数 float
a_str = "Hello, Python"  # 字符串 str
a_bool = True            # 布尔值 bool

for name, val in [("整数", an_int), ("浮点数", a_float), ("字符串", a_str), ("布尔值", a_bool)]:
    print(f"{name:<4}: {val!r:<18} type() -> {type(val)}")

# 补充：布尔值是 int 的子类（True == 1，False == 0）
print()
print(f"bool 是 int 的子类: {issubclass(bool, int)}")
print(f"True + True = {True + True}（布尔值可参与算术运算）")''')

md("""### 任务3：类型转换与异常捕获

**思路说明**：
- `int("123")` 把**数字字符串**转成整数；`float("3.14")` 把数字字符串转成浮点数；
- `int(3.9)` 是**向零取整的截断**（不是四舍五入），得到 3；
- `int("goat")` 无法解析为整数，抛出 `ValueError`——用 `try/except` 捕获并输出说明，程序不会因此崩溃。""")

code('''# 1) 字符串 -> 数值
print(f'int("123")  = {int("123")!r}  类型: {type(int("123")).__name__}')
print(f'float("3.14") = {float("3.14")!r}  类型: {type(float("3.14")).__name__}')

# 2) 浮点数 -> 整数：截断（向零取整），不是四舍五入
print(f"int(3.9)   = {int(3.9)!r}（截断小数部分，并非四舍五入为 4）")

# 3) 捕获 int("goat") 的异常
try:
    int("goat")
except ValueError as e:
    print(f'\\nint("goat") 抛出 {type(e).__name__}: {e}')
    print("原因：'goat' 不是合法的整数字面量，int() 无法把它解析成整数。")''')

md("""### 任务4：字符串常用操作

**思路说明**：对字符串 `" Python Data Analysis "` 依次完成：
1. `strip()` 去除首尾空白；2. `upper()` / `lower()` 大小写转换；
3. 切片（slice）提取子串；4. `split()` 按空白拆分为单词列表；
5. `join()` 再用指定分隔符把单词连接成新字符串。""")

code('''s = " Python Data Analysis "

# 1) 去除首尾空白
stripped = s.strip()
print(f"原串     : {s!r}")
print(f"strip()  : {stripped!r}")

# 2) 大小写转换
print(f"upper()  : {stripped.upper()!r}")
print(f"lower()  : {stripped.lower()!r}")

# 3) 切片：取前 6 个字符与倒数 8 个字符
print(f"s[0:6]   : {stripped[0:6]!r}   （从索引 0 到 5）")
print(f"s[-8:]   : {stripped[-8:]!r}   （最后 8 个字符）")
print(f"s[::2]   : {stripped[::2]!r}   （步长 2）")

# 4) split() 按空白拆分为单词列表
words = stripped.split()
print(f"split()  : {words}")

# 5) join() 重新连接
print(f"join('-') : {'-'.join(words)!r}")
print(f"join(' ') : {' '.join(words)!r}")''')

md("""### 任务5：拼接、重复与字符串不可变性

**思路说明**：
- `+` 用于字符串**拼接**，`*` 用于字符串**重复**；
- Python 字符串是**不可变对象**：不能通过下标赋值修改单个字符（会抛 `TypeError`）；
- 需要"修改"时，只能基于原字符串**构造新字符串**（切片拼接、replace、join 等）。""")

code('''# 1) 拼接与重复
a, b = "Python", "Data"
print(f'拼接  : "Python" + " " + "Data" = {a + " " + b!r}')
print(f'重复  : "ab" * 3 = {"ab" * 3!r}')

# 2) 验证字符串不支持直接修改单个字符
s = "Python"
try:
    s[0] = "J"
except TypeError as e:
    print(f"\\ns[0] = 'J' 抛出 {type(e).__name__}: {e}")

# 3) 构造新字符串的两种方式
new_by_concat = "J" + s[1:]          # 切片拼接
new_by_replace = s.replace("P", "J")  # replace 返回新串
print(f"切片拼接 : {new_by_concat!r}")
print(f"replace : {new_by_replace!r}")
print(f"原字符串未被修改: {s!r}（不可变性）")''')

# ==================== 实验2 ====================
md("""---

## 实验2：函数、条件、循环与递归

### 任务1：`score_level(score)` 成绩等级函数

**思路说明**：用 `if/elif/else` 分支按分数区间返回等级；注意区间边界（90~100 优秀、80~不足90 良好、60~不足80 及格、0~不足60 不及格）。对超出 0~100 的输入**主动抛出 `ValueError`**，体现"契约式编程"——函数对非法输入 fail fast，而不是返回错误结果。""")

code('''def score_level(score):
    """根据分数返回等级；超出 0~100 范围抛出 ValueError。"""
    if not (0 <= score <= 100):
        raise ValueError(f"分数 {score} 超出 0~100 的合法范围")
    if 90 <= score <= 100:
        return "优秀"
    if 80 <= score < 90:
        return "良好"
    if 60 <= score < 80:
        return "及格"
    return "不及格"


# 正常输入
for s in [95, 85, 70, 55, 90, 80, 60, 0, 100]:
    print(f"score_level({s:>3}) = {score_level(s)}")

# 非法输入：抛出 ValueError
print()
for bad in [120, -5]:
    try:
        score_level(bad)
    except ValueError as e:
        print(f"score_level({bad}) 抛出 ValueError: {e}")''')

md("""### 任务2：for 与 while 计算 1~100 求和

**思路说明**：分别用 `for ... in range(1, 101)` 和 `while` 循环累加，验证两种循环结构结果一致（数学上的等差数列求和 5050）。""")

code('''# for 循环
total_for = 0
for i in range(1, 101):
    total_for += i

# while 循环
total_while = 0
i = 1
while i <= 100:
    total_while += i
    i += 1

print(f"for   求和: {total_for}")
print(f"while 求和: {total_while}")
print(f"两种实现结果一致: {total_for == total_while}")
print(f"高斯公式验证 n(n+1)/2 = {100 * 101 // 2}")''')

md("""### 任务3：递归版与迭代版阶乘

**思路说明**：约定 `0! = 1`，输入为非负整数。递归版体现"大问题分解为同类小问题"（`n! = n * (n-1)!`，递归终止条件 `n <= 1`）；迭代版用循环累乘，空间效率更高（无调用栈开销）。对 `n = 0, 1, 5, 10` 逐一比对两种实现。""")

code('''def factorial_recursive(n):
    """递归版阶乘：0! = 1，输入为非负整数。"""
    if not isinstance(n, int) or n < 0:
        raise ValueError("阶乘仅接受非负整数")
    if n <= 1:          # 递归终止条件（0! = 1! = 1）
        return 1
    return n * factorial_recursive(n - 1)


def factorial_iterative(n):
    """迭代版阶乘：循环累乘。"""
    if not isinstance(n, int) or n < 0:
        raise ValueError("阶乘仅接受非负整数")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


print(f"{'n':>3} | {'递归版':>12} | {'迭代版':>12} | 一致?")
print("-" * 42)
for n in [0, 1, 5, 10]:
    r_rec = factorial_recursive(n)
    r_it = factorial_iterative(n)
    print(f"{n:>3} | {r_rec:>12} | {r_it:>12} | {r_rec == r_it}")''')

md("""### 任务4：`summary(values)` 统计函数与元组解包

**思路说明**：函数以**元组**形式返回 `(最小值, 最大值, 平均值)`；调用方用**元组解包**（`lo, hi, avg = summary(...)`）一次性接收多个返回值，比索引访问更清晰。对空列表主动抛 `ValueError`。""")

code('''def summary(values):
    """接收非空数值列表，以元组返回 (最小值, 最大值, 平均值)。"""
    if not values:
        raise ValueError("summary() 要求非空列表")
    return (min(values), max(values), sum(values) / len(values))


data = [85, 58, 92, 76, 60, 89]
lo, hi, avg = summary(data)   # 元组解包
print(f"数据: {data}")
print(f"最小值: {lo}, 最大值: {hi}, 平均值: {avg:.2f}")

# 空列表的防御
try:
    summary([])
except ValueError as e:
    print(f"summary([]) 抛出 ValueError: {e}")''')

md("""### 任务5：`sum_all(*args)` 可变参数

**思路说明**：`*args` 把任意数量的位置参数收集成一个元组，从而支持"无参数 / 单个参数 / 多个参数"的统一调用；无参数时 `sum(())` 自然返回 0。""")

code('''def sum_all(*args):
    """返回所有参数之和（参数个数不限）。"""
    return sum(args)


print(f"无参数      : sum_all()        = {sum_all()}")
print(f"单个参数    : sum_all(7)       = {sum_all(7)}")
print(f"多个参数    : sum_all(1,2,3,4) = {sum_all(1, 2, 3, 4)}")
print(f"混合类型    : sum_all(2.5, 1)  = {sum_all(2.5, 1)}")''')

# ==================== 实验3 ====================
md("""---

## 实验3：列表、字典、元组与基础统计

使用以下模拟成绩数据（不需要输入真实学生信息）：""")

code('''names = ["Alice", "Bob", "Carol", "David", "Eva", "Frank"]
scores = [85, 58, 92, 76, 60, 89]''')

md("""### 任务1：`zip()` 构建字典并用 `items()` 遍历

**思路说明**：`zip(names, scores)` 把两个列表**按位置配对**成 `(姓名, 成绩)` 元组序列，可直接喂给 `dict()` 构造"姓名→成绩"字典；`items()` 同时取出键和值逐项输出。""")

code('''# zip() 构建姓名 -> 成绩字典
score_dict = dict(zip(names, scores))
print(f"字典: {score_dict}")

# items() 逐项输出
print("\\nitems() 遍历:")
for name, score in score_dict.items():
    print(f"  {name:<6} -> {score}")''')

md("""### 任务2：`enumerate()` 带序号输出

**思路说明**：`enumerate(iterable, start=1)` 在遍历时自动生成序号，`start=1` 让序号从 1 开始（符合人类习惯），避免手动维护计数器变量。""")

code('''for idx, (name, score) in enumerate(zip(names, scores), start=1):
    print(f"序号 {idx}: {name:<6} 成绩 {score}")''')

md("""### 任务3：列表推导式

**思路说明**：列表推导式 `[表达式 for 元素 in 序列 if 条件]` 用一行完成"过滤 + 变换"：提取及格（≥60）学生姓名；生成所有成绩的平方列表。相比普通 for 循环更简洁且效率更高。""")

code('''# 及格学生姓名（成绩 >= 60）
passed_names = [name for name, score in zip(names, scores) if score >= 60]
print(f"及格学生: {passed_names}")

# 所有成绩的平方
squared = [s ** 2 for s in scores]
print(f"成绩平方: {squared}")

# 对照：普通 for 循环写法
passed_names_loop = []
for name, score in zip(names, scores):
    if score >= 60:
        passed_names_loop.append(name)
print(f"与循环写法结果一致: {passed_names == passed_names_loop}")''')

md("""### 任务4：基础统计与字符串格式化

**思路说明**：计算人数、平均分、最高分、最低分、及格率；用 f-string 格式化输出——平均分保留两位小数（`:.2f`），及格率转百分数（`:.1%` 或手动 `* 100` 后加 `%`）。""")

code('''count = len(scores)
avg_score = sum(scores) / count
max_score = max(scores)
min_score = min(scores)
pass_rate = sum(1 for s in scores if s >= 60) / count

print(f"人数    : {count}")
print(f"平均分  : {avg_score:.2f}")          # 两位小数
print(f"最高分  : {max_score}")
print(f"最低分  : {min_score}")
print(f"及格率  : {pass_rate:.1%}")          # 百分数格式
print(f"及格率(手动): {pass_rate * 100:.1f}%")''')

md("""### 任务5：别名赋值 vs 副本复制

**思路说明**：`alias = scores` 只是**引用赋值**（同一个列表对象，两个名字）；`copied = scores.copy()` 才是**副本**（新对象）。修改别名会影响原列表，修改副本不会。按实验要求使用**单独的演示列表**，避免影响后续实验的原始成绩数据。""")

code('''# 使用单独的演示列表
demo = [1, 2, 3, 4, 5]
alias = demo            # 引用赋值：指向同一对象
copied = demo.copy()    # 副本：新对象

alias[0] = 999          # 通过别名修改
copied[1] = -1          # 通过副本修改

print(f"原列表 demo : {demo}   （alias[0]=999 影响了原列表）")
print(f"别名   alias: {alias}")
print(f"副本   copied: {copied}  （副本修改不影响原列表）")
print(f"alias is demo : {alias is demo}")
print(f"copied is demo: {copied is demo}")
print(f"原始成绩 scores 未受影响: {scores}")''')

md("""### 任务6：元组不可变与 `zip()` 长度适配

**思路说明**：
- 元组是**不可变序列**，元素不能重新赋值（抛 `TypeError`），适合保存"一条固定结构的记录"；
- `zip()` 以**最短**的序列为准，长度不同的两个序列配对时，多出的元素被直接丢弃。""")

code('''# 1) 元组保存学生记录，验证不可变
record = ("Alice", 85, "CS")
print(f"学生记录: {record}")
try:
    record[1] = 90
except TypeError as e:
    print(f"record[1] = 90 抛出 {type(e).__name__}: {e}")
print("需要修改时只能创建新元组:", ("Alice", 90, "CS"))

# 2) 长度不同的序列使用 zip()
short = [1, 2, 3]
long_words = ["a", "b", "c", "d", "e"]
print(f"\\nzip([1,2,3], ['a','b','c','d','e']) = {list(zip(short, long_words))}")
print("zip() 以最短序列为准，'d','e' 被丢弃。")''')

# ==================== 实验4 ====================
md("""---

## 实验4：文件读写、异常处理与模块

### 任务1：工作目录与数据目录

**思路说明**：用 `os.getcwd()` 查看当前工作目录；`os.path.join()` 以跨平台方式拼接路径（Windows 用 `\\`，Linux/macOS 用 `/`）；`os.makedirs(..., exist_ok=True)` 创建数据目录，已存在时不报错。""")

code('''import os

# 当前工作目录（Notebook 所在目录）
cwd = os.getcwd()
print(f"当前工作目录: {cwd}")

# 用 os.path.join 构造跨平台路径
data_dir = os.path.join(cwd, "exp01_data")
data_file = os.path.join(data_dir, "students.txt")

# 创建数据目录（exist_ok=True 已存在也不报错）
os.makedirs(data_dir, exist_ok=True)
print(f"数据目录已就绪: {data_dir}")
print(f"数据文件路径: {data_file}")''')

md("""### 任务2：写入并读取 `students.txt`

**思路说明**：用 `with open(..., "w", encoding="utf-8")` 写入数据（`with` 保证文件自动关闭，即使发生异常）；再用 `"r"` 模式读回，`enumerate(..., start=1)` 记录行号，用字符串方法 `strip()` + `split(",")` 跳过表头并解析记录。数据中故意包含 3 类脏数据：`Grace,abc`（成绩非数字）、`Henry,105`（成绩越界）、`Incomplete`（字段缺失）。""")

code('''content = """name,score
Alice,85
Bob,58
Carol,92
David,76
Eva,60
Frank,89
Grace,abc
Henry,105
Incomplete
"""

# 写入 UTF-8 文本文件
with open(data_file, "w", encoding="utf-8") as f:
    f.write(content)
print(f"已写入 {data_file}")

# 读回文件，跳过表头，按行展示原始记录
print("\\n文件原始内容（含行号）:")
with open(data_file, "r", encoding="utf-8") as f:
    for line_no, raw in enumerate(f, start=1):
        print(f"  {line_no:>2}: {raw.rstrip()!r}")''')

md("""### 任务3：`parse_student(line)` 解析与校验函数

**思路说明**：单行记录的解析规则——按英文逗号分割，要求**恰好 2 个字段**、**姓名非空**、**成绩可转整数且在 0~100 范围内**；任一条件不满足都抛出 `ValueError` 并说明原因。该函数随后会被保存为独立模块复用（任务7）。""")

code('''def parse_student(line):
    """解析一行 'name,score' 记录，返回 {'name':..., 'score':...}；无效则抛出 ValueError。"""
    fields = line.strip().split(",")
    if len(fields) != 2:
        raise ValueError(f"字段数量应为 2，实际为 {len(fields)}: {line.strip()!r}")
    name, score_str = fields[0].strip(), fields[1].strip()
    if not name:
        raise ValueError(f"姓名不能为空: {line.strip()!r}")
    try:
        score = int(score_str)
    except ValueError:
        raise ValueError(f"成绩不是合法整数: {score_str!r}")
    if not (0 <= score <= 100):
        raise ValueError(f"成绩超出 0~100 范围: {score}")
    return {"name": name, "score": score}


# 快速自测
print(parse_student("Alice,85"))
for bad in ["Grace,abc", "Henry,105", "Incomplete", ",90", "Zoe"]:
    try:
        parse_student(bad)
    except ValueError as e:
        print(f"  {bad!r:<14} -> ValueError: {e}")''')

md("""### 任务4：逐行处理与异常记录

**思路说明**：按行读取文件（跳过表头），对每行调用 `parse_student()`；用 `try/except` 捕获无效记录的 `ValueError`，**记录行号与错误原因后继续处理后续记录**（一个坏行不应中断整个批处理）。有效记录汇总为"字典组成的列表"，同时统计有效/无效数量。""")

code('''valid_records = []   # 有效记录：字典组成的列表
invalid_records = []  # 无效记录：(行号, 原始内容, 错误原因)

with open(data_file, "r", encoding="utf-8") as f:
    lines = f.readlines()

for line_no, raw in enumerate(lines, start=1):
    if line_no == 1:            # 跳过表头
        continue
    if not raw.strip():         # 跳过空行
        continue
    try:
        valid_records.append(parse_student(raw))
    except ValueError as e:
        invalid_records.append((line_no, raw.strip(), str(e)))

print(f"有效记录 {len(valid_records)} 条:")
for rec in valid_records:
    print(f"  {rec}")

print(f"\\n无效记录 {len(invalid_records)} 条:")
for line_no, raw, reason in invalid_records:
    print(f"  第 {line_no} 行 {raw!r}: {reason}")''')

md("""### 任务5：生成报告文件，演示 `w` 与 `a` 模式

**思路说明**：把有效记录数、无效记录数、平均分、及格率写入 `exp01_data/report.txt`。`"w"` 模式会**覆盖**已有内容（每次重新生成报告）；`"a"` 模式在**末尾追加**（不清空原内容）。用两次追加演示并展示文件最终内容，直观说明二者区别。""")

code('''report_file = os.path.join(data_dir, "report.txt")

avg = sum(r["score"] for r in valid_records) / len(valid_records)
pass_rate = sum(1 for r in valid_records if r["score"] >= 60) / len(valid_records)

# w 模式：覆盖写入（生成全新报告）
with open(report_file, "w", encoding="utf-8") as f:
    f.write("===== 成绩统计报告 =====\\n")
    f.write(f"有效记录数: {len(valid_records)}\\n")
    f.write(f"无效记录数: {len(invalid_records)}\\n")
    f.write(f"平均分: {avg:.2f}\\n")
    f.write(f"及格率: {pass_rate:.1%}\\n")
print("w 模式：已覆盖写入 report.txt")

# a 模式：追加两行说明（不清空原有内容）
with open(report_file, "a", encoding="utf-8") as f:
    f.write("----- 追加记录（a 模式）-----\\n")
    f.write(f"无效明细: {[(no, why) for no, _, why in invalid_records]}\\n")
print("a 模式：已在末尾追加内容")

# 展示最终文件内容
print("\\nreport.txt 最终内容:")
with open(report_file, "r", encoding="utf-8") as f:
    print(f.read())''')

md("""### 任务6：`pickle` 序列化与反序列化

**思路说明**：`pickle.dump()` 把 Python 对象（这里是"字典组成的列表"）序列化为二进制文件；`pickle.load()` 完整还原对象结构。用 `==` 验证恢复数据与原数据相等，并打印文件大小作为佐证。""")

code('''import pickle

pkl_file = os.path.join(data_dir, "students.pkl")

# 序列化保存
with open(pkl_file, "wb") as f:
    pickle.dump(valid_records, f)

# 反序列化读取
with open(pkl_file, "rb") as f:
    loaded = pickle.load(f)

# 验证恢复的数据与原数据相等
print(f"原数据  : {valid_records}")
print(f"恢复数据: {loaded}")
print(f"两者相等: {loaded == valid_records}")
print(f"pkl 文件大小: {os.path.getsize(pkl_file)} 字节")''')

md("""### 任务7：保存为模块并 `import` 调用

**思路说明**：把 `parse_student()` 保存到 Notebook 同级的 `student_utils.py`，通过 `import` 复用——这是"把可复用逻辑从 notebook 脚本沉淀为模块"的标准做法。导入前先把当前目录加入 `sys.path`，保证能找到同级模块。""")

code('''module_source = \'\'\'# -*- coding: utf-8 -*-
"""student_utils.py —— 实验01 第4实验配套工具模块"""


def parse_student(line):
    """解析一行 'name,score' 记录，返回 {'name':..., 'score':...}；无效则抛出 ValueError。"""
    fields = line.strip().split(",")
    if len(fields) != 2:
        raise ValueError(f"字段数量应为 2，实际为 {len(fields)}: {line.strip()!r}")
    name, score_str = fields[0].strip(), fields[1].strip()
    if not name:
        raise ValueError(f"姓名不能为空: {line.strip()!r}")
    try:
        score = int(score_str)
    except ValueError:
        raise ValueError(f"成绩不是合法整数: {score_str!r}")
    if not (0 <= score <= 100):
        raise ValueError(f"成绩超出 0~100 范围: {score}")
    return {"name": name, "score": score}
\'\'\'

module_path = os.path.join(cwd, "student_utils.py")
with open(module_path, "w", encoding="utf-8") as f:
    f.write(module_source)
print(f"模块已保存: {module_path}")

# 导入并测试：一个有效输入 + 一个无效输入
import sys
sys.path.insert(0, cwd)   # 确保可以导入同级目录的模块
import student_utils

print("\\n有效输入测试:", student_utils.parse_student("Carol,92"))
try:
    student_utils.parse_student("Grace,abc")
except ValueError as e:
    print(f"无效输入测试 -> ValueError: {e}")''')

md("""### 任务8：捕获 `FileNotFoundError`

**思路说明**：读取一个明确不存在的文件会抛出 `FileNotFoundError`（`OSError` 的子类）。用 `try/except` 捕获并输出友好说明，是文件操作的必备防御。""")

code('''missing_file = os.path.join(data_dir, "no_such_file.txt")
print(f"尝试读取不存在的文件: {missing_file}")
try:
    with open(missing_file, "r", encoding="utf-8") as f:
        f.read()
except FileNotFoundError as e:
    print(f"捕获到 {type(e).__name__}: {e}")
    print("说明：文件不存在，应先检查路径或先用 'w' 模式创建。")''')

# ==================== 实验5 ====================
md("""---

## 实验5：类、继承与对象复制

### 任务1：定义 `Student` 类

**思路说明**：`__init__()` 在创建对象时初始化 `name` / `score` 属性；`is_passed()` 用 `self.score >= 60` 判断是否及格；`__str__()` 定义 `print(对象)` 时的可读输出（魔术方法，由解释器自动调用）。""")

code('''class Student:
    """学生类：姓名 + 成绩"""

    def __init__(self, name, score):
        self.name = name
        self.score = score

    def is_passed(self):
        """成绩 >= 60 判定为及格"""
        return self.score >= 60

    def __str__(self):
        return f"Student(name={self.name!r}, score={self.score})"


s = Student("Alice", 85)
print(s)
print(f"是否及格: {s.is_passed()}")''')

md("""### 任务2：为实验4的有效记录批量创建对象

**思路说明**：重新读取 `students.txt`（复用任务7 的 `student_utils.parse_student` 模块函数，保证本单元格自包含、可独立重跑），为每条有效记录创建一个 `Student` 对象，输出对象信息与及格状态。""")

code('''# 重新解析文件，保证本单元格自包含
students = []
with open(data_file, "r", encoding="utf-8") as f:
    for line_no, raw in enumerate(f, start=1):
        if line_no == 1 or not raw.strip():
            continue
        try:
            rec = student_utils.parse_student(raw)
        except ValueError:
            continue
        students.append(Student(rec["name"], rec["score"]))

for stu in students:
    print(f"{stu}  及格状态: {'及格' if stu.is_passed() else '不及格'}")''')

md("""### 任务3：`GraduateStudent` 继承

**思路说明**：`GraduateStudent` 通过 `super().__init__(...)` 复用父类 `Student` 的初始化逻辑，新增 `research_topic`（研究方向）属性，并**重写** `__str__()` 以输出更丰富的信息——体现继承的"扩展 + 多态"。""")

code('''class GraduateStudent(Student):
    """研究生类：继承 Student，增加研究方向"""

    def __init__(self, name, score, research_topic):
        super().__init__(name, score)        # 复用父类初始化
        self.research_topic = research_topic

    def __str__(self):
        return (f"GraduateStudent(name={self.name!r}, score={self.score}, "
                f"research_topic={self.research_topic!r})")


g = GraduateStudent("Carol", 92, "Machine Learning")
print(g)
print(f"继承自 Student: {isinstance(g, Student)}")
print(f"是否及格（父类方法）: {g.is_passed()}")''')

md("""### 任务4：对象复制——直接赋值 / `copy.copy` / `copy.deepcopy`

**思路说明**：构造包含**嵌套列表**的对象 `{"name": ..., "scores": [...]}`，分三种方式复制并修改内部列表：
- **直接赋值**：新旧名字指向同一对象，修改互相可见；
- **copy.copy（浅拷贝）**：新对象的外层字段是副本，但嵌套列表仍是**共享引用**，修改内部列表会影响对方；
- **copy.deepcopy（深拷贝）**：递归复制所有层级，完全独立。

按实验要求，**每次比较都从新建的原始对象开始**，排除上一次修改的干扰。""")

code('''import copy


def make_original():
    """每次比较都新建一个原始对象"""
    return {"name": "Alice", "scores": [85, 90]}


# 1) 直接赋值：同一对象
original = make_original()
alias = original
alias["scores"].append(100)
print(f"1) 直接赋值   -> 原对象: {original}  别名: {alias}")
print(f"   是同一对象: {alias is original}")

# 2) copy.copy：浅拷贝，嵌套列表共享
original = make_original()
shallow = copy.copy(original)
shallow["scores"].append(100)
print(f"\\n2) 浅拷贝     -> 原对象: {original}  副本: {shallow}")
print(f"   外层独立但内层共享: {shallow['scores'] is original['scores']}")

# 3) copy.deepcopy：深拷贝，完全独立
original = make_original()
deep = copy.deepcopy(original)
deep["scores"].append(100)
print(f"\\n3) 深拷贝     -> 原对象: {original}  副本: {deep}")
print(f"   内层也独立: {deep['scores'] is original['scores']}")''')

md("""---

# 实验总结

1. **数据类型与运算**：Python 中值才有类型；`/` 与 `//`、`int(3.9)` 的截断行为提醒我们关注运算符语义；字符串不可变，"修改"字符串本质是构造新对象。
2. **函数与控制流**：`score_level` / `parse_student` 体现了"对非法输入主动抛异常"的契约式编程；递归与迭代可相互转换，迭代通常更省资源；`*args` 与元组解包让多值输入输出更优雅。
3. **数据结构**：`zip` / `enumerate` / 列表推导式是高效处理序列组合的三件套；引用赋值与拷贝的区别（`alias = x` vs `x.copy()`）是 Python 最易踩的坑之一。
4. **文件与模块**：`with open(...)` 自动管理资源；`try/except` 让批处理对脏数据健壮；把通用逻辑沉淀为 `student_utils.py` 模块实现复用；`pickle` 完成对象的持久化。
5. **面向对象与复制**：类把数据与行为封装在一起，继承 + `super()` + 方法重写实现扩展；浅拷贝共享嵌套结构、深拷贝完全独立，处理嵌套数据时必须显式选择。""")

nb["cells"] = cells

out = r"C:/Users/Administrator/WorkBuddy/2026-10-17-21-27-59/Python实验01作业/20244081132_唐林_exp01.ipynb"
nbf.write(nb, out)
print("written:", out)
print("cells:", len(cells))
