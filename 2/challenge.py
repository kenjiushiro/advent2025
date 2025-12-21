file_path = 'input.txt'

id_ranges = open(file_path).read().split(',')

def is_invalid(n):
    str_len = len(n)
    if str_len % 2 != 0:
        return False
    half = int(str_len / 2)

    first_half = n[0:half]
    second_half = n[half:]

    return first_half == second_half

def is_invalid2(line):
    str_len = len(line)
    multiples =  [i for i in range(1, str_len) if str_len % i == 0]
    for n in multiples:
        result = [line[i:i+n] for i in range(0, len(line), n)]
        first = result[0]
        rest = result[1:]
        if all(x == first for x in rest):
            return True
    return False

total = 0

for id_range in id_ranges:
    [start, end] = id_range.split('-')
    for n in range(int(start), int(end)):
        if (is_invalid2(str(n))):
            total += n
print(f'Total sum: {total}')
