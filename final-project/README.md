# 《计算机导论》期末大作业

三个算法问题的 Python 3 实现。算法设计、正确性依据与复杂度分析详见仓库根目录的
《计算机导论期末大作业_技术选型与算法设计报告.md》。

## 目录结构

```
final-project/
├── README.md
├── problem1/                 # 数塔最大路径和
│   ├── solution.py
│   ├── sample_input.txt
│   ├── sample_output.txt
│   └── test_cases.txt
├── problem2/                 # 项链最大收集数
│   ├── solution.py
│   ├── sample_input.txt
│   ├── sample_output.txt
│   └── test_cases.txt
├── problem3/                 # 01 串博弈
│   ├── solution.py
│   ├── sample_input.txt      # 题目样例输入
│   ├── sample_output.txt     # 题目样例输出
│   └── test_cases.txt
└── tests/
    └── test_all.py           # 样例 + 边界 + 随机对拍
```

## 运行环境

Python 3.8+，无第三方依赖。

## 问题一：数塔最大路径和（动态规划）

- 算法：自底向上 DP，`dp[i][j] = a[i][j] + max(dp[i+1][j], dp[i+1][j+1])`；
  从塔顶逐层选择 DP 值较大的子节点以还原一条最优路径（左右相等时固定选左，输出确定）。
- 复杂度：时间 O(n²)，空间 O(n²)。

题目未规定输入格式，本项目约定：

- 输入：第一行层数 n，随后 n 行，第 i 行 i 个整数（允许负数）。
- 输出：第一行最大路径和；第二行一条最优路径（从顶到底，空格分隔）。

```
python3 problem1/solution.py < problem1/sample_input.txt
```

样例输出：最大和 `30`，路径 `7 3 8 7 5`。

## 问题二：项链最大收集数（倍增序列 + 连续段预处理）

- 算法：构造 `T = S + S` 把环形展开为线性；预处理 `right[i]`（向右同色连续长度）
  与 `left[i]`（向左同色连续长度）；枚举切口 i 时两端可收集
  `min(N, right[i] + left[i+N-1])` 颗，取最大值。
- 复杂度：时间 O(N)，空间 O(N)。文件内另附 O(N²) 朴素实现 `brute_force` 用于对拍。

题目未规定输入格式，本项目约定：

- 输入：两行，第一行 N；第二行长度为 N 的序列，珠子用 `B/W`（黑/白，大小写均可）
  或 `0/1`（0 为黑、1 为白）表示。也兼容只给一行序列、不写 N 的输入。
- 输出：第一行最多可收集的珠子数；第二行剪开位置 k（1 ≤ k ≤ N），
  表示在第 k 颗珠子之后剪开，k = N 表示在第 N 颗与第 1 颗之间。

```
python3 problem2/solution.py < problem2/sample_input.txt
```

## 问题三：01 串博弈（二叉 Trie + 树上博弈 DP + 增量更新）

- 规则抽象：每一手之后存活串共享同一前缀，因此一次操作等价于在 Trie 中
  “保留”一个非空子树；保留空子树（抹光所有串）的一方立即失败。
- 胜负递推：`win(u) = 存在非空子节点 v 使 win(v) == False
  （并注意选择空子树会立即失败）`。
- 增量更新：每插入一个串，只沿插入路径自底向上重算 `win`，
  路径之外子树无变化；全部插入总复杂度 O(L)（L 为所有串长之和）。
- 最后把相邻且胜者相同的前缀区间合并输出。

输入输出格式与题目一致：

```
python3 problem3/solution.py < problem3/sample_input.txt
# 与 problem3/sample_output.txt 对比
```

## 测试

```
python3 tests/test_all.py
```

覆盖：

- 三题样例端到端测试（子进程方式运行 solution.py 并与 sample_output.txt 比对）；
- 边界用例：单层数塔、全负数、大整数、全同色项链、单颗珠子、交替序列、
  单字符串、长度变化导致胜者翻转等；
- 随机数据对拍：问题一 300 组、问题二 500 组、问题三 300 组，
  与暴力算法逐一比较；
- 非法输入处理：应报错退出而不是崩溃或静默出错。

## 说明

第一、二题题目未给出正式输入格式，以上格式为本项目约定。
若课堂统一了输入格式，只需调整各 `solution.py` 中的解析函数
（`read_tower` / `read_beads`），算法核心不受影响。
