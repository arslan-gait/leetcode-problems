"""
aabbcc
a:2
b:2
c:2

abcabc

so every time we use the next largest counter


"""

from collections import Counter
import heapq


class Solution:
    def reorganizeString(self, s: str) -> str:
        res = []
        counter = Counter(s)

        heap = [(count, char) for char, count in counter.items()]
        heapq.heapify_max(heap)

        prev_count = 0
        prev_char = None

        while heap:
            cur_count, cur_char = heapq.heappop_max(heap)
            print(f'popped {cur_count}, {cur_char}')
            res.append(cur_char)
            print(f'res={res}')

            if prev_char and prev_count > 0:
                heapq.heappush_max(heap, (prev_count, prev_char))
                print(f'pushed {prev_count}, {prev_char} back to heap')

            prev_count = cur_count - 1
            prev_char = cur_char
            print(f'prev_count={prev_count}, prev_char={prev_char}', end='\n\n')

        return "".join(res) if len(res) == len(s) else ""


# assert Solution().reorganizeString('aab') == 'aba'
Solution().reorganizeString('aabbcc')
# assert Solution().reorganizeString('aabbb') == 'babab'
# assert Solution().reorganizeString('aabbbc') == 'bcabab'
# assert Solution().reorganizeString('aabbbcc') == 'abababc'
# assert Solution().reorganizeString('aabbbcc') == 'abababc'