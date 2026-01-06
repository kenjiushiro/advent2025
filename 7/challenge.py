file_path = 'input.txt'

class TachyonTree:
    def __init__(self, lines: list[str]):
        self.lines = lines

    def split_beams(self):
        beams = [list(self.lines[0]).index('S')]

        tree = [list(self.lines[0])]

        for row in range(1, len(self.lines)):
            line = list(self.lines[row])
            for beam in set([b for b in beams]):
                if line[beam] == '.':
                    line[beam] = '|'
                elif line[beam] == '^':
                    beams.remove(beam)
                    beams.append(beam - 1)
                    beams.append(beam + 1)
                    line[beam - 1] = '|'
                    line[beam + 1] = '|'
            layer = ['|' if i in beams and line[i] == '.' else line[i]
                for i in range(0, len(line))]

            tree.append(layer)

        return tree

with open(file_path, 'r') as file:
    lines = [line.strip() for line in file]

tachyon = TachyonTree(lines)

tree = tachyon.split_beams()

counter = 0
for i in range(len(tree) - 1, 1, -1):
    for l in range(0, len(tree[i])):
        if tree[i][l] == '^' and tree[i - 1][l] == '|':
            counter += 1
print(counter)
