
class Solution:
    def pancakeSort(self, arr: List[int]) -> List[int]:
        res = []
        n = len(arr)

        for size in range(n, 1, -1):
            max_index = arr.index(size)

            # Bring the largest element to the top
            if max_index != size - 1:
                arr[:max_index + 1] = arr[:max_index + 1][::-1]
                res.append(max_index + 1)

                # Move it to its correct position
                arr[:size] = arr[:size][::-1]
                res.append(size)

        return res
