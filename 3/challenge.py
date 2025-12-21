file_path = 'input.txt'

class MaxJoltageFinder():
    def __init__(self, battery_length):
        self.battery_length = battery_length

    def get_max_battery(self, battery):
        numbers = [int(i) for i in battery]
        maxes = []
        lower_limit = 0

        for i in range(0, self.battery_length):
            upper_limit = self.battery_length - 1 - i
            sub_list = numbers[lower_limit:-upper_limit] if upper_limit != 0 else numbers[lower_limit:]
            print(f'{lower_limit} {upper_limit}')
            print(sub_list)
            max_number = max(sub_list)
            max_index = sub_list.index(max_number)
            maxes.append({
                'number': max_number,
                'index': max_index + lower_limit
            })
            lower_limit += max_index
            numbers[lower_limit] = 0

        print(maxes)
        max_battery = int(''.join([str(i['number']) for i in sorted(maxes, key = lambda max: max['index'])]))
        print(battery)
        print(max_battery)
        return max_battery

    def get_total(self, batteries):
        return sum([self.get_max_battery(battery) for battery in batteries])

with open(file_path, 'r') as file:
    batteries = [line.strip() for line in file]
    finder = MaxJoltageFinder(12)
    print(finder.get_total(batteries))
