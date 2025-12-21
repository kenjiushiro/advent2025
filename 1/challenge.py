file_path = 'input.txt'

class Lock():
    current_pos = 50
    zero_count = 0
    def increment(self):
        self.current_pos += 1
        self.check_lock()

    def decrement(self):
        self.current_pos -= 1
        self.check_lock()

    def check_lock(self):
        if self.current_pos % 100 == 0:
            self.current_pos = 0
            self.zero_count += 1

    def turn_lock(self, instruction):
        direction = instruction.strip()[0]
        amount = int(instruction.strip()[1:])
        if direction == 'L':
            for _ in range(0, amount):
                self.decrement()
        if direction == 'R':
            for _ in range(0, amount):
                self.increment()


with open(file_path, 'r') as file:
    lock = Lock()
    for line in file:
        lock.turn_lock(line)
    print(f'Zeros: {lock.zero_count}')
