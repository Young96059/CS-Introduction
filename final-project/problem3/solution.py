#!/usr/bin/env python3
"""问题三：01 串博弈 —— 二叉 Trie + 树上博弈 DP + 增量更新

规则抽象：
- 第 i 手在 0/1 中选择一个 b，抹掉第 i 位为 b 的串，以及长度不足 i 的串；
  操作后若所有串都被抹掉，该操作者失败。
- 每一手之后，存活串都具有某个共同的长度为 i 的前缀，
  因此一次操作等价于在 Trie 中“保留”一个非空子树（即走向一个非空子节点）；
  若保留的是空子树（所有串都被抹掉），当前玩家立即失败。

胜负递推（win(u)：轮到当前玩家在节点 u 操作时是否必胜）：
    win(u) = 存在非空子节点 v，使得 win(v) == False
- 若 u 没有子节点：任何选择都会抹光所有串，当前玩家必败。

增量更新：
- 每加入一个串，只沿插入路径自底向上重算 win；
- 路径之外的节点子树没有变化，胜负状态不受影响；
- 全部插入总复杂度 O(L)，L 为所有串长度之和。

输入/输出格式：与题目一致。
    输入：第一行 n，随后 n 行 01 串；
    输出：若干行 "胜者 start end"，相邻区间胜者互异，按 start 递增。
"""
import sys


class TrieNode:
    __slots__ = ("children", "count", "win")

    def __init__(self):
        self.children = [None, None]  # children[b]：追加字符 b 后的子节点
        self.count = 0    # 经过该节点的串数（记录信息，便于调试/扩展）
        self.win = False  # 轮到当前玩家在该节点操作时是否必胜


class DynamicGame:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, s):
        """插入一个 01 串，返回插入后根节点的胜负状态（Adam 是否必胜）。"""
        node = self.root
        path = [node]
        node.count += 1

        for pos, ch in enumerate(s):
            if ch not in "01":
                raise ValueError(f"第 {pos + 1} 个字符不是 0/1：{s!r}")
            bit = ord(ch) - ord('0')

            if node.children[bit] is None:
                node.children[bit] = TrieNode()

            node = node.children[bit]
            node.count += 1
            path.append(node)

        # 自底向上更新插入路径上的胜负状态
        for node in reversed(path):
            node.win = any(
                child is not None and not child.win
                for child in node.children
            )

        return self.root.win


def solve(strings):
    """对每个前缀返回胜者：True = Adam，False = Eve。"""
    game = DynamicGame()
    return [game.insert(s) for s in strings]


def iter_ranges(winners):
    """把胜负数组合并为 (胜者名, start, end) 区间，下标从 1 开始且连续。"""
    n = len(winners)
    start = 0
    for i in range(1, n + 1):
        if i == n or winners[i] != winners[start]:
            name = "Adam" if winners[start] else "Eve"
            yield name, start + 1, i
            start = i


def merge_ranges(winners):
    return list(iter_ranges(winners))


def main():
    tokens = sys.stdin.read().split()
    if not tokens:
        print("输入错误：输入为空", file=sys.stderr)
        sys.exit(1)

    try:
        n = int(tokens[0])
        if n <= 0:
            raise ValueError("串数必须为正整数")
        strings = tokens[1:]
        if len(strings) != n:
            raise ValueError(f"期望 {n} 个 01 串，实际读到 {len(strings)} 个")
        winners = solve(strings)
    except ValueError as e:
        print(f"输入错误：{e}", file=sys.stderr)
        sys.exit(1)

    for name, start, end in iter_ranges(winners):
        print(name, start, end)


if __name__ == "__main__":
    main()
