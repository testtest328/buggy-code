# buggy-code

一份**故意写满 bug** 的 Python 反面教材。几乎是每一行都有坑，用来练「找 bug」或演示 Python 常见陷阱。

> ⚠️ 这是反面示例，**不要**把这些写法用到生产代码里。

## 文件

- `buggy_code.py` —— 24 个精心埋设的 bug，主程序从第一个开始依次踩雷，在第 4 个就抛出 `UnboundLocalError` 中断。

## 运行

```bash
python3 buggy_code.py
```

想单独触发每一个 bug，可以 import 后逐个调用：

```python
import buggy_code as b
b.add_item(1); b.add_item(2)   # 可变默认参数：[1, 2]
b.make_grid(2, 2)              # 浅拷贝：[[1, 0], [1, 0]]
b.tricky()                     # finally 吞异常：42
```

## Bug 清单

| # | 函数 | 现象 | 类型 |
|---|------|------|------|
| 1 | `add_item` | 多次调用共享同一个默认列表 `[1, 2]` | 可变默认参数 |
| 2 | `is_adult` | `1000 is 18` → `False` | `is` 比较整数值 |
| 3 | `accumulate` | `UnboundLocalError` | 赋值前被当作局部引用 |
| 4 | `sorted_scores` | 返回 `None` | `list.sort()` 原地排序 |
| 5 | `mean([])` | `ZeroDivisionError` | 空序列除零 |
| 6 | `add_two` | 返回 `None` | 漏 `return` |
| 7 | `pairwise` | `IndexError` | off-by-one，循环越界 |
| 8 | `remove_evens` | `[4, 1]`，偶数 4 被跳过 | 迭代时修改列表 |
| 9 | `make_multipliers` | `[20, 20, 20]` | 闭包 late binding |
| 10 | `greet_age` | `TypeError` | 字符串与整数相加 |
| 11 | `print_area` | `NameError: radius` | 变量名拼写错误 |
| 12 | `get_config({})` | `KeyError: 'timeout'` | 字典直接取值 |
| 13 | `make_grid` | `[[1, 0], [1, 0]]` | 浅拷贝 + 列表乘法 |
| 14 | `pick` | `pick(True, 0, 5)` → `5` | `and/or` 当三元 |
| 15 | `find` | 找不到返回 `None`，类型不统一 | 返回值不一致 |
| 16 | `tricky` | `42`，异常被吞 | `finally` 里 `return` |
| 17 | `read_first_line` | `UnsupportedOperation` | 写模式去读文件 |
| 18 | `double_input` | `"3"` 变成 `"33"` | `input` 返回 `str` |
| 19 | `almost_equal` | `0.1+0.2 == 0.3` → `False` | 浮点精度用 `==` |
| 20 | `log_time` | 时间戳永远不变 | 默认参数定义时求值 |
| 21 | `safe_div` | `safe_div(1,0)` → `0` | 异常捕获过宽 |
| 22 | `concat` | O(n²) 性能陷阱 | 循环里 `+=` 拼字符串 |
| 23 | `zip_long` | `[(1, 4)]`，静默丢数据 | `zip` 按最短截断 |
| 24 | `discount` | 优先级 + 魔数 | 三元表达式误用 |

## License

MIT
