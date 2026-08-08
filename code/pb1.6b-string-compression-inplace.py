from typing import List


class Solution:
    def compress(self, chars: List[str]) -> int:
        i, write = 0, 0
        n = len(chars)
        while i < n:
            j = i
            while j < n and chars[j] == chars[i]:
                j += 1
            count = j - i

            chars[write] = chars[i]
            write += 1
            if count > 1:
                for ch in str(count):
                    chars[write] = ch
                    write += 1
            i = j
        return write


if __name__ == "__main__":
    s = Solution()

    chars1 = ["a", "a", "b", "b", "c", "c", "c"]
    assert s.compress(chars1) == 6 and chars1[:6] == ["a", "2", "b", "2", "c", "3"]

    chars2 = ["a"]
    assert s.compress(chars2) == 1 and chars2[:1] == ["a"]

    chars3 = ["a", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b"]
    assert s.compress(chars3) == 4 and chars3[:4] == ["a", "b", "1", "2"]

    chars4 = ["a", "a", "a"]
    assert s.compress(chars4) == 2 and chars4[:2] == ["a", "3"]

    chars5 = ["a", "b", "c"]
    assert s.compress(chars5) == 3 and chars5[:3] == ["a", "b", "c"]

    print("all tests pass")
