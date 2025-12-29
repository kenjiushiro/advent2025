file_path = 'input.txt'

class TachyonTree:
    def __init__(self, lines: list[str]):
        self.lines = lines

    def split_beams(self):
        beams = [list(self.lines[0]).index('S')]
        splits = 0
        for line in self.lines:
            layer = list(line)
            splitters = [i for i, x in enumerate(layer) if x == '^']
            print(beams)
            for beam in beams:
                if beam in splitters:
                    splits += 1
                    beams.remove(beam)
                    beams.append(beam - 1)
                    beams.append(beam + 1)
                    beams = list(set(beams))
        return splits

with open(file_path, 'r') as file:
    lines = [line.strip() for line in file]

tree = TachyonTree(lines)

print(tree.split_beams())
