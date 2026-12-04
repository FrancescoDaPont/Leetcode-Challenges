"""
Part A1: Invoice Gaps (≈ 20 min)
Accountants need invoice numbers without gaps. You receive a list of invoice references
in the format PREFIX/YEAR/NUMBER, for example INV/2026/0004. The list is in no particular order.
For every PREFIX/YEAR pair, numbering should run from 1 to the highest number seen. Write
invoice_gaps(refs). It returns the missing references, with consecutive missing numbers
merged into a range, sorted by prefix, then year, then number. Keep the same zero-padding as the input.

refs = ["INV/2026/0004", "INV/2026/0001", "INV/2026/0002", "INV/2026/0008",
        "BILL/2026/0002", "INV/2025/0003"]

Output:
["BILL/2026/0001", "INV/2025/0001-0002", "INV/2026/0003", "INV/2026/0005-0007"]

Input	Output
["INV/2026/0001", "INV/2026/0002"]	[]
[]	[]

"""


class Solution:
    def invoice_gaps(self, refs: list[str]) -> list[str]:
        result = []
        pref_dict = {}
        refs.sort(key=lambda x: x.split("/"))

        for inv in refs:
            inv_parts = inv.split("/")
            prefix = inv_parts[0] + "/" + inv_parts[1]
            if prefix not in pref_dict:
                pref_dict[prefix] = [int(inv_parts[2])]
            else:
                pref_dict[prefix].append(int(inv_parts[2]))

        for k in pref_dict:
            inv_nums: list[int] = pref_dict[k]

            i = 0
            while i < (len(inv_nums)):
                if inv_nums[i] > i + 1:
                    missing_env = k + "/" + str(i + 1).zfill(4)
                    last_num: int = None
                    inv_nums.insert(i, i + 1)

                    for n in range(i + 2, inv_nums[i + 1]):
                        last_num = n
                        inv_nums.insert(n, n)
                        i += 1

                    if last_num:
                        missing_env += "-" + str(last_num).zfill(4)

                    result.append(missing_env)

                i += 1

        return result


test_refs = []

solver = Solution()
result = solver.invoice_gaps(test_refs)
print(result)
