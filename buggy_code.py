#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
buggy_code.py —— 故意写满 bug 的 Python 反面教材
用途：找 bug 练习 / 演示常见陷阱。几乎每一处都有问题。
"""

import math
import time

# ---- BUG 1: 可变默认参数，多次调用共享同一个列表 ----
def add_item(item, bucket=[]):
    bucket.append(item)
    return bucket

# ---- BUG 2: 用 is 比较整数值（小整数缓存不可靠）----
def is_adult(age):
    return age is 18

# ---- BUG 3: UnboundLocalError（赋值前被当作局部引用）----
total = 0
def accumulate(x):
    total = total + x
    return total

# ---- BUG 4: list.sort() 原地排序，返回 None ----
def sorted_scores(scores):
    return scores.sort()

# ---- BUG 5: 空序列除零 ----
def mean(values):
    return sum(values) / len(values)

# ---- BUG 6: 漏掉 return，永远返回 None ----
def add_two(a, b):
    a + b

# ---- BUG 7: off-by-one，循环越界 ----
def pairwise(data):
    result = []
    for i in range(len(data)):          # 应为 len(data) - 1
        result.append(data[i] + data[i + 1])
    return result

# ---- BUG 8: 迭代时修改列表，元素被跳过 ----
def remove_evens(nums):
    for n in nums:
        if n % 2 == 0:
            nums.remove(n)
    return nums

# ---- BUG 9: 闭包 late binding，三个 lambda 都捕获同一个 i ----
def make_multipliers():
    fs = []
    for i in range(3):
        fs.append(lambda x: x * i)
    return fs

# ---- BUG 10: 字符串与整数相加 TypeError ----
def greet_age(name, age):
    return "你好 " + name + "，你今年 " + age + " 岁"

# ---- BUG 11: 变量名拼写错误 NameError ----
def area_of_circle(radius):
    return math.pi * radius ** 2

def print_area(raduis):
    return area_of_circle(radius)       # raduis 拼错

# ---- BUG 12: 字典直接取值，缺键 KeyError，无默认值 ----
def get_config(cfg):
    return cfg["timeout"] / cfg["attempts"]

# ---- BUG 13: 浅拷贝 + 列表乘法，内层列表共享 ----
def make_grid(rows, cols):
    grid = [[0] * cols] * rows
    grid[0][0] = 1                      # 整列都会被改成 1
    return grid

# ---- BUG 14: 用 and/or 当三元，假值操作数被吞掉 ----
def pick(cond, a, b):
    return cond and a or b

# ---- BUG 15: 循环变量 / 返回值不一致 ----
def find(items, target):
    for item in items:
        if item == target:
            found = True
            break
    else:
        found = False
        return None                     # 没找到返回 None，类型不统一
    return found

# ---- BUG 16: finally 里的 return 吞掉异常和返回值 ----
def tricky():
    try:
        return 1 / 0
    finally:
        return 42

# ---- BUG 17: 文件没关闭，且用写模式去读 ----
def read_first_line(path):
    f = open(path, "w")
    return f.readline()

# ---- BUG 18: input 返回 str，直接乘法变成字符串复制 ----
def double_input():
    x = input("数字: ")
    return x * 2                        # "3" -> "33"，不是 6

# ---- BUG 19: 浮点精度用 == 比较 ----
def almost_equal(a, b):
    return a == b                       # 0.1 + 0.2 == 0.3 为 False

# ---- BUG 20: 默认参数在定义时求值，时间戳永远不变 ----
def log_time(ts=time.time()):
    return ts

# ---- BUG 21: 异常捕获过宽，把真实错误伪装成 0 ----
def safe_div(a, b):
    try:
        return a / b
    except Exception:
        return 0

# ---- BUG 22: 循环里用 += 拼字符串，O(n^2) 性能陷阱 ----
def concat(strings):
    s = ""
    for x in strings:
        s += x
    return s

# ---- BUG 23: zip 按最短的截断，静默丢数据 ----
def zip_long(a, b):
    return list(zip(a, b))

# ---- BUG 24: 三元表达式优先级 + 魔数，意图混乱 ----
def discount(price, rate):
    return price - price * rate / 100 if rate > 0 else price - 10

# ---- 主程序：依次踩雷 ----
if __name__ == "__main__":
    print(add_item(1))                          # [1]
    print(add_item(2))                          # [1, 2]  ← 不是 [2]
    print(is_adult(1000))                       # False（大整数不缓存）
    print(accumulate(5))                        # UnboundLocalError
    print(sorted_scores([3, 1, 2]))             # None
    print(mean([]))                             # ZeroDivisionError
    print(add_two(1, 2))                        # None
    print(pairwise([1, 2, 3]))                  # IndexError
    print(remove_evens([2, 4, 6, 1]))           # [4, 1]，偶数 4 被跳过
    print([f(10) for f in make_multipliers()])  # [20, 20, 20]
    print(greet_age("小明", 18))               # TypeError
    print(print_area(2))                        # NameError: raduis
    print(get_config({}))                       # KeyError
    print(make_grid(2, 2))                      # [[1, 1], [1, 1]]
    print(pick(True, 0, 5))                     # 5（应为 0）
    print(find([1, 2], 9))                      # None
    print(tricky())                             # 42，异常被吞
    print(read_first_line("/etc/hosts"))        # UnsupportedOperation: not readable
    print(almost_equal(0.1 + 0.2, 0.3))         # False
    print(safe_div(1, 0))                       # 0，错误被伪装
