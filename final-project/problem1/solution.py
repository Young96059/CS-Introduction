#!/usr/bin/env python3
"""问题一：数塔最大路径和 —— 自底向上动态规划

状态定义：
    dp[i][j] = 从第 i 层第 j 个节点出发，走到塔底能获得的最大路径和
边界：
    dp[n-1][j] = a[n-1][j]（最后一层）
转移：
    dp[i][j] = a[i][j] + max(dp[i+1][j], dp[i+1][j+1])
答案：
    dp[0][0]
路径还原：
    choice[i][j] 记录从 (i, j) 出发时选择左下(0)还是右下(1)；
    左右子节点最优值相同时固定选左，保证输出确定。

复杂度：时间 O(n^2)，空间 O(n^2)。

输入格式（题目未规定，本项目约定）：
    第一行一个整数 n（层数），随后 n 行，第 i 行有 i 个整数。
输出格式：
    第一行：最大路径和
    第二行：一条最优路径上的数字（从顶到底，空格分隔）
"""
import sys


def max_path_sum(tower):
    """返回 (最大路径和, 一条最优路径[数值列表])。tower[i] 为第 i 层。"""
    n = len(tower)
    if n == 0:
        return 0, []

    # dp 直接拷贝数塔，计算完成后 dp[i][j] 即从 (i, j) 出发到底层的最大和
    dp = [row[:] for row in tower]
    choice = [[0] * len(row) for row in tower]

    # 自底向上：最后一层是边界，从倒数第二层开始递推
    for i in range(n - 2, -1, -1):
        for j in range(i + 1):
            if dp[i + 1][j] >= dp[i + 1][j + 1]:
                dp[i][j] += dp[i + 1][j]
                choice[i][j] = 0  # 左下
            else:
                dp[i][j] += dp[i + 1][j + 1]
                choice[i][j] = 1  # 右下

    # 从顶部按记录的方向还原一条最优路径
    path = []
    j = 0
    for i in range(n):
        path.append(tower[i][j])
        if i < n - 1:
            j += choice[i][j]

    return dp[0][0], path


def read_tower(text):
    """解析输入：第一行 n，随后 n 行每行 i 个整数。"""
    lines = [line.split() for line in text.strip().splitlines() if line.strip()]
    if not lines:
        raise ValueError("输入为空")

    n = int(lines[0][0])
    if n <= 0:
        raise ValueError(f"层数应为正整数，实际为 {n}")
    if len(lines) - 1 < n:
        raise ValueError(f"期望 {n} 层数据，实际只有 {len(lines) - 1} 层")

    tower = []
    for i in range(n):
        row = [int(x) for x in lines[i + 1]]
        if len(row) != i + 1:
            raise ValueError(f"第 {i + 1} 层应有 {i + 1} 个数，实际得到 {len(row)} 个")
        tower.append(row)
    return tower


def main():
    try:
        tower = read_tower(sys.stdin.read())
        total, path = max_path_sum(tower)
    except ValueError as e:
        print(f"输入错误：{e}", file=sys.stderr)
        sys.exit(1)

    print(total)
    print(" ".join(map(str, path)))


if __name__ == "__main__":
    main()
