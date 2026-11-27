#!/usr/bin/env python3
"""问题二：项链最大收集数 —— 倍增序列 + 连续段预处理

思路：
1. 令 T = S + S，把环形序列展开成线性序列，跨首尾的连续段在 T 中变普通区间；
2. right[i]：T 中从 i 开始向右连续同色的长度；
   left[i] ：T 中到 i 为止向左连续同色的长度；
3. 枚举切口 i（0 <= i < N），展开后窗口为 T[i .. i+N-1]：
       从左端收集 right[i] 颗，从右端收集 left[i+N-1] 颗，
       两者相加，且总数不超过 N（全同色时避免重复计数）；
4. 取所有切口中的最大值。

复杂度：时间 O(N)，空间 O(N)。朴素 O(N^2) 实现见 brute_force（供对拍）。

输入格式（题目未规定，本项目约定）：
    两行：第一行 N；第二行长度为 N 的珠子序列。
    珠子用 B/W（黑/白，大小写均可）或 0/1 表示。
    （也兼容只给一行序列、不写 N 的输入。）
输出格式：
    第一行：最多可收集的珠子数
    第二行：剪开位置 k（1 <= k <= N），表示在第 k 颗珠子之后剪开，
            k = N 表示在第 N 颗与第 1 颗之间
"""
import sys

VALID_CHARS = set("BWbw01")


def max_beads(s):
    """返回 (最多收集数, 最佳切口 cut)。

    cut 为 0-based 窗口起点：剪开后从原序列第 cut 颗（0-based）开始展开，
    即剪口在 cut-1 与 cut 之间；cut = 0 表示首尾之间。
    """
    n = len(s)
    if n == 0:
        return 0, 0

    t = s + s
    m = len(t)

    right = [1] * m  # right[i]: 从 i 开始向右的同色连续长度
    left = [1] * m   # left[i] : 到 i 为止向左的同色连续长度

    for i in range(m - 2, -1, -1):
        if t[i] == t[i + 1]:
            right[i] = right[i + 1] + 1

    for i in range(1, m):
        if t[i] == t[i - 1]:
            left[i] = left[i - 1] + 1

    best = -1
    best_cut = 0
    for i in range(n):
        total = right[i] + left[i + n - 1]
        if total > n:  # 两段重叠说明整条项链同色，最多只能收 N 颗
            total = n
        if total > best:
            best = total
            best_cut = i

    return best, best_cut


def brute_force(s):
    """O(N^2) 朴素枚举：逐个切口直接模拟收集过程，用作正确性基准。"""
    n = len(s)
    if n == 0:
        return 0
    best = 0
    for cut in range(n):
        line = s[cut:] + s[:cut]
        # 从左端收集
        l = 1
        while l < n and line[l] == line[0]:
            l += 1
        # 从右端收集（不与左段重叠）
        r = 0
        if l < n:
            r = 1
            while r < n - l and line[n - 1 - r] == line[-1]:
                r += 1
        best = max(best, l + r)
    return best


def read_beads(text):
    """解析输入，返回 (n, s)。支持 'N + 序列' 或单独一行序列。"""
    tokens = text.split()
    if not tokens:
        raise ValueError("输入为空")

    if len(tokens) == 1:
        s = tokens[0]
    elif len(tokens) == 2:
        n = int(tokens[0])
        s = tokens[1]
        if n != len(s):
            raise ValueError(f"N = {n}，但序列长度为 {len(s)}")
    else:
        raise ValueError("输入应为两行：N 和珠子序列")

    bad = set(s) - VALID_CHARS
    if bad:
        raise ValueError(f"序列中出现非法字符：{''.join(sorted(bad))}")

    return len(s), s.upper().translate(str.maketrans("01", "BW"))


def main():
    try:
        n, s = read_beads(sys.stdin.read())
        count, cut = max_beads(s)
    except ValueError as e:
        print(f"输入错误：{e}", file=sys.stderr)
        sys.exit(1)

    # 转换为 1-based “在第 k 颗之后剪开”的表示
    k = cut if cut > 0 else n
    print(count)
    print(k)


if __name__ == "__main__":
    main()
