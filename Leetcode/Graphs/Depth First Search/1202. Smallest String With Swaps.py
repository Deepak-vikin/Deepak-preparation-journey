"""
You are given a string s, and an array of pairs of indices in the string pairs where pairs[i] = [a, b] indicates 2 indices(0-indexed) of the string.

You can swap the characters at any pair of indices in the given pairs any number of times.

Return the lexicographically smallest string that s can be changed to after using the swaps.



Example 1:

Input: s = "dcab", pairs = [[0,3],[1,2]]
Output: "bacd"
Explaination:
Swap s[0] and s[3], s = "bcad"
Swap s[1] and s[2], s = "bacd"
Example 2:

Input: s = "dcab", pairs = [[0,3],[1,2],[0,2]]
Output: "abcd"
Explaination:
Swap s[0] and s[3], s = "bcad"
Swap s[0] and s[2], s = "acbd"
Swap s[1] and s[2], s = "abcd"
"""


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        graph = {}
        for u, v in pairs:
            graph.setdefault(u, []).append(v)
            graph.setdefault(v, []).append(u)
        global_visited = set([])

        def dfs(i):
            nonlocal res, idx
            res += s[i]
            idx.append(i)
            visited.add(i)
            for ch in graph.get(i, []):
                if ch not in visited:
                    dfs(ch)
            return res

        lst = []
        g = []
        for i in range(len(s)):
            if i not in global_visited:
                res = ""
                idx = []
                visited = set([])
                dfs(i)
                lst.append(sorted(res))
                global_visited.update(visited)
                g.append(sorted(visited))
        ans = [None] * len(s)
        for i in range(len(g)):
            for j in range(len(g[i])):
                ans[g[i][j]] = lst[i][j]
        return "".join(ans)
obj=Solution()
res=obj.smallestStringWithSwaps("dcab","bacd")
print(res)

