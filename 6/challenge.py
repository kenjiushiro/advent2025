import math
file_path = 'input.txt'

class CephalopodCalculator:
    def __init__(self, lines):
        self.lines = lines

    def simple_sum(self):
        lines = [list(filter(lambda x: x != '', line.strip().split(' '))) for line in self.lines]
        total = 0

        for i in range(0, len(lines[0])):
            a = int(lines[0][i])
            b = int(lines[1][i])
            c = int(lines[2][i])
            d = int(lines[3][i])

            op = lines[4][i]

            if op == '*':
                total += a * b * c * d
            if op == '+':
                total += a + b + c + d

        return total

    def cephalopod_sum(self):
        ops = self.lines[-1]
        op = ops[0]
        nums: list[int] = []
        result = 0
        total = 0

        for i in range(0, len(ops)):
            if ops[i] != ' ':
                if nums and op == '+':
                    result = sum(nums)
                if nums and op == '*':
                    result = math.prod(nums)

                total += result
                result = 0
                nums = []
                op = ops[i]

            listn = [self.lines[n][i] for n in range(0, len(self.lines) - 1)]

            if all((x == '\n' for x in listn)):
                break

            if any((x != ' ' for x in listn)):
                l = ''.join(listn)
                n = int(l)
                nums.append(n)

        return total

lines = []
with open(file_path, 'r') as file:
    lines = [line for line in file]
    calc = CephalopodCalculator(lines)
    # n = calc.simple_sum()
    n = calc.cephalopod_sum()
    print(n)
