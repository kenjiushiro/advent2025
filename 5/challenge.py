import itertools

fresh_file_path = 'fresh.txt'
available_file_path = 'available.txt'

class FreshChecker():
    def __init__(self, lines: list[tuple[int, int]], available):
        self.lines = lines
        self.fresh_ranges = [range(start, end + 1) for [start, end] in lines]
        self.available = available

    def is_fresh(self, ingredient):
        return any(ingredient in fresh_range for fresh_range in self.fresh_ranges)

    def filter_fresh(self):
        return [ingredient for ingredient in self.available if self.is_fresh(ingredient)]

    def merge(self, rng: tuple[int, int], ranges: list[tuple[int, int]]):
        lower = rng[0]
        upper = rng[1]

        if not len(ranges):
            ranges.append(rng)
            return

        for i in range(len(ranges)):
            l = ranges[i][0]
            u = ranges[i][1]

            if lower < l < u < upper:
                print(f'Contains and replaces {l} {u}')
                ranges[i] = rng
                return
            elif l <= lower <= upper <= u:
                print(f'Contained by {l} {u}')
                return
            elif lower < l < upper < u:
                print(f'Merging {(lower, u)}')
                ranges[i] = (lower, u)
                return
            elif l < lower < u < upper:
                print(f'Merging {(l, upper)}')
                ranges[i] = (l, upper)
                return
        print(f'Appended')
        ranges.append(rng)

    def get_all_freshes(self):
        processed_ranges = []
        ranges = self.lines
        for rng in ranges:
            self.merge(rng, processed_ranges)
        return processed_ranges

lines = []
with open(fresh_file_path, 'r') as file:
    lines = [line.strip().split('-') for line in file]
    lines = [(int(line[0]), int(line[1])) for line in lines]

available_ingredients = []
with open(available_file_path, 'r') as file:
    available_ingredients = [int(line.strip()) for line in file]

checker = FreshChecker(lines, available_ingredients)
all_freshes = checker.get_all_freshes()

total = 0
for r in all_freshes:
    sum = r[1]-r[0]+1
    total += sum

    print(f'{r} {sum}')

print(total)
