#!/usr/bin/env python3
"""全部测试：三题样例端到端 + 边界用例 + 随机数据与暴力算法对拍。

运行：python3 tests/test_all.py
"""
import importlib.util
import random
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


p1 = load("solution1", "problem1/solution.py")
p2 = load("solution2", "problem2/solution.py")
p3 = load("solution3", "problem3/solution.py")

passed = 0


def check(cond, msg):
    global passed
    assert cond, msg
    passed += 1


# ---------------- 问题一：数塔 ----------------

def brute_max_path(tower):
    """枚举所有 2^(n-1) 条路径求最大和。"""
    best = -float("inf")

    def dfs(i, j, acc):
        nonlocal best
        acc += tower[i][j]
        if i == len(tower) - 1:
            best = max(best, acc)
            return
        dfs(i + 1, j, acc)
        dfs(i + 1, j + 1, acc)

    dfs(0, 0, 0)
    return best


def test_problem1():
    tower = [[7], [3, 8], [8, 1, 0], [2, 7, 4, 4], [4, 5, 2, 6, 5]]
    total, path = p1.max_path_sum(tower)
    check(total == 30, f"经典数塔最大和应为 30，得到 {total}")
    check(path == [7, 3, 8, 7, 5], f"经典数塔路径不对：{path}")

    total, path = p1.max_path_sum([[-5]])
    check(total == -5 and path == [-5], "单层数塔")

    total, path = p1.max_path_sum([[-1], [-2, -3], [-4, -5, -6]])
    check(total == -7, f"全负数数塔应为 -7，得到 {total}")
    check(sum(path) == total, "全负数路径之和应与最优值一致")

    total, _ = p1.max_path_sum([[10**9], [10**9, 10**9 - 1]])
    check(total == 2 * 10**9, "大整数数塔")

    rng = random.Random(1)
    for _ in range(300):
        n = rng.randint(1, 7)
        tower = [[rng.randint(-10, 10) for _ in range(i + 1)] for i in range(n)]
        total, path = p1.max_path_sum(tower)
        expect = brute_max_path(tower)
        check(total == expect, f"对拍失败：tower={tower}，dp={total}，brute={expect}")
        check(len(path) == n and sum(path) == total, f"路径校验失败：{path}")


# ---------------- 问题二：项链 ----------------

def bead_count_for_cut(s, cut):
    """按题面规则，直接计算在 cut 处剪开能收集的数量。"""
    n = len(s)
    line = s[cut:] + s[:cut]
    l = 1
    while l < n and line[l] == line[0]:
        l += 1
    r = 0
    if l < n:
        r = 1
        while r < n - l and line[n - 1 - r] == line[-1]:
            r += 1
    return l + r


def test_problem2():
    check(p2.max_beads("WWWWWW")[0] == 6, "全白项链应收集 6 颗")
    check(p2.max_beads("BBBB")[0] == 4, "全黑项链应收集 4 颗")
    check(p2.max_beads("BWBWBW")[0] == 2, "黑白交替项链应为 2")
    check(p2.max_beads("B")[0] == 1, "单颗项链应为 1")
    count, cut = p2.max_beads("BWWB")
    check(count == 4, f"BWWB 应收集 4 颗，得到 {count}")
    check(bead_count_for_cut("BWWB", cut) == 4, "BWWB 的最佳切口位置不对")

    rng = random.Random(2)
    for _ in range(500):
        n = rng.randint(1, 12)
        s = "".join(rng.choice("BW") for _ in range(n))
        expect = p2.brute_force(s)
        count, cut = p2.max_beads(s)
        check(count == expect, f"对拍失败：s={s}，fast={count}，brute={expect}")
        check(bead_count_for_cut(s, cut) == expect,
              f"最佳切口校验失败：s={s}，cut={cut}")


# ---------------- 问题三：01 串博弈 ----------------

def brute_winner(strings):
    """按题面规则直接递归模拟（动态过滤字符串），返回 Adam 是否必胜。"""
    pool = tuple(strings)

    @lru_cache(maxsize=None)
    def alive(prefix):
        L = len(prefix)
        return tuple(s for s in pool if len(s) >= L and s[:L] == prefix)

    @lru_cache(maxsize=None)
    def win(prefix):
        i = len(prefix) + 1  # 当前轮次（1 开始）
        for choice in (0, 1):
            kept = "1" if choice == 0 else "0"  # 抹掉所选位，留下相反位的串
            if not alive(prefix + kept):
                continue  # 选择它会抹光所有串 → 当前玩家立即失败，不取
            if not win(prefix + kept):
                return True
        return False

    return win("")


def test_problem3():
    check(p3.solve(["0"]) == [True], "单个 0：Adam 必胜")
    check(p3.solve(["00"]) == [False], "单个 00：第 3 手 Adam 被迫抹掉最后一串，Eve 必胜")
    check(p3.solve(["0", "1"]) == [True, True], "0,1：两个前缀均 Adam 必胜")
    check(p3.solve(["0", "00"]) == [True, False], "0,00：前缀 1 Adam，前缀 2 Eve")
    check(p3.solve(["0", "1", "00"]) == [True, True, True],
          "0,1,00：三个前缀均 Adam 必胜")
    check(p3.solve(["10101", "1011"]) == [True, False], "样例前两个串：Adam，Eve")

    winners = [True, False, False, True, False, False, True, True, True, True]
    expect = [("Adam", 1, 1), ("Eve", 2, 3), ("Adam", 4, 4),
              ("Eve", 5, 6), ("Adam", 7, 10)]
    check(p3.merge_ranges(winners) == expect, "merge_ranges 区间合并错误")

    rng = random.Random(3)
    for _ in range(300):
        n = rng.randint(1, 6)
        strings = ["".join(rng.choice("01") for _ in range(rng.randint(1, 4)))
                   for _ in range(n)]
        winners = p3.solve(strings)
        for k in range(1, n + 1):
            expect = brute_winner(strings[:k])
            check(winners[k - 1] == expect,
                  f"对拍失败：strings={strings[:k]}，"
                  f"fast={winners[k - 1]}，brute={expect}")
        ranges = p3.merge_ranges(winners)
        check(ranges[0][1] == 1 and ranges[-1][2] == n, "区间应覆盖 1..n")
        for (name, _, end), (nxt, nstart, _) in zip(ranges, ranges[1:]):
            check(end + 1 == nstart, "区间应连续")
            check(name != nxt, "相邻区间胜者应互异")


# ---------------- 端到端样例测试（走 stdin/stdout） ----------------

def run_solution(rel, input_text):
    proc = subprocess.run(
        [sys.executable, str(ROOT / rel)],
        input=input_text, capture_output=True, text=True,
    )
    assert proc.returncode == 0, f"{rel} 运行失败：{proc.stderr}"
    return proc.stdout.strip()


def test_samples():
    check(run_solution("problem2/solution.py", "4\nBbBb\n") == "4\n4", "混合大小写的同色项链")
    check(run_solution("problem2/solution.py", "0B1w") == "4\n4", "两种颜色编码混用")
    cases = [
        ("problem1", "数塔"),
        ("problem2", "项链"),
        ("problem3", "01 串博弈"),
    ]
    for name, title in cases:
        inp = (ROOT / name / "sample_input.txt").read_text(encoding="utf-8")
        expect = (ROOT / name / "sample_output.txt").read_text(encoding="utf-8").strip()
        got = run_solution(f"{name}/solution.py", inp)
        check(got == expect, f"{title}样例输出不一致：\n得到：\n{got}\n期望：\n{expect}")


def test_invalid_input():
    """非法输入应报错退出（退出码非 0），而不是崩溃或静默出错。"""
    proc = subprocess.run(
        [sys.executable, str(ROOT / "problem1/solution.py")],
        input="2\n1\n", capture_output=True, text=True,
    )
    check(proc.returncode != 0, "数塔数据不完整时应报错退出")

    proc = subprocess.run(
        [sys.executable, str(ROOT / "problem2/solution.py")],
        input="5\nBWWB\n", capture_output=True, text=True,
    )
    check(proc.returncode != 0, "项链 N 与序列长度不符时应报错退出")


# ---------------- 主程序 ----------------

def main():
    test_problem1()
    print("问题一测试通过（边界 + 300 组随机对拍）")
    test_problem2()
    print("问题二测试通过（边界 + 500 组随机对拍）")
    test_problem3()
    print("问题三测试通过（边界 + 300 组随机对拍）")
    test_samples()
    print("三题样例端到端测试通过")
    test_invalid_input()
    print("非法输入处理测试通过")
    print(f"\n全部测试通过，共 {passed} 项断言。")


if __name__ == "__main__":
    main()
