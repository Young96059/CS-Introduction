# 《计算机导论》期末大作业

三个算法问题的 Python 3 完整实现，包含算法设计报告、可运行代码与自动化测试。

## 题目概览

| 题目 | 内容 | 核心算法 | 复杂度 |
|---|---|---|---|
| [问题一](final-project/problem1/) | 数塔最大路径和 | 自底向上动态规划 + 路径还原 | 时间 O(n²)，空间 O(n²) |
| [问题二](final-project/problem2/) | 项链最大收集数（环形黑白珠） | 倍增序列 + 连续段预处理 | 时间 O(N)，空间 O(N) |
| [问题三](final-project/problem3/) | 01 串博弈（Adam vs Eve） | 二叉 Trie + 树上博弈 DP + 增量更新 | 时间 O(L)，L 为所有串长之和 |

## 目录结构

```
CS-Introduction/
├── README.md                              # 本文件
├── 大作业题目.pdf                          # 课程原始题目
├── 计算机导论期末大作业_技术选型与算法设计报告.md   # 完整的算法设计与分析报告
└── final-project/
    ├── README.md                          # 各题算法说明与输入输出格式
    ├── problem1/                          # 数塔最大路径和
    │   ├── solution.py
    │   ├── sample_input.txt / sample_output.txt
    │   └── test_cases.txt
    ├── problem2/                          # 项链最大收集数
    │   ├── solution.py
    │   ├── sample_input.txt / sample_output.txt
    │   └── test_cases.txt
    ├── problem3/                          # 01 串博弈
    │   ├── solution.py
    │   ├── sample_input.txt / sample_output.txt
    │   └── test_cases.txt
    └── tests/
        └── test_all.py                    # 样例 + 边界 + 随机对拍测试
```

## 快速开始

环境要求：**Python 3.8+**，仅使用标准库，无第三方依赖。

```bash
# 运行三道题（标准输入读入，结果输出到标准输出）
python3 final-project/problem1/solution.py < final-project/problem1/sample_input.txt
python3 final-project/problem2/solution.py < final-project/problem2/sample_input.txt
python3 final-project/problem3/solution.py < final-project/problem3/sample_input.txt

# 运行完整测试套件
python3 final-project/tests/test_all.py
```

## 输入输出格式

- **问题三**：输入输出格式与题目完全一致。
- **问题一、二**：题目未给出正式输入格式，本项目采用约定格式（问题一：首行层数 n + n 行数塔；问题二：首行 N + 一行 B/W 序列）。详细约定见 [final-project/README.md](final-project/README.md) 与设计报告第 7.2 节。

## 测试覆盖

`tests/test_all.py` 包含：

- 三题样例端到端测试（子进程运行并与样例输出比对）
- 边界用例（单层数塔、全负数、全同色项链、单字符串、胜者翻转等）
- 随机对拍：问题一 300 组、问题二 500 组、问题三 300 组，与暴力算法逐一比较
- 非法输入处理（应报错退出而非崩溃）

## 文档

- 算法设计、正确性论证与复杂度分析：见根目录《计算机导论期末大作业_技术选型与算法设计报告.md》
- 各题实现细节说明：见 [final-project/README.md](final-project/README.md)
- 原始题目：[大作业题目.pdf](大作业题目.pdf)
