# -*- coding: utf-8 -*-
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
