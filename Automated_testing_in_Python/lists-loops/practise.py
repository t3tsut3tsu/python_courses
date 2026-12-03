numbers = [1, 2, 3, 4, 5]
for i in range(len(numbers)):
    print(numbers[i])
numbers.append(6)
print('==============================================')
for i in range(len(numbers)):
    print(numbers[i])
print('==============================================')
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
print(days[2])
print('==============================================')
custom_list = ['one', 'two', 'four']
for i in range(len(custom_list)):
    print(custom_list[i])
print('==============================================')
custom_list.append('three')
custom_list.remove('four')
for i in range(len(custom_list)):
    print(custom_list[i])
print('==============================================')
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for i in range(len(numbers)):
    print(numbers[i] ** 2)
print('==============================================')
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for i in range(len(numbers)):
    print(numbers[i] + 2)
print('==============================================')
numbers1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
numbers2 = [1, 2, 3, 4, 5]
print(numbers1 > numbers2)
print(numbers1 < numbers2)
print(numbers1 == numbers2)
print(numbers1 != numbers2)
print('==============================================')


class Order:
    def __init__(self, customer_name, items=None):
        self.customer_name = customer_name
        self.items = items


order1 = Order("Dilan", ['soap', 'table', 'rope'])
items_str = ', '.join(order1.items)
print(f'Order for {order1.customer_name}: {items_str}.')
print('==============================================')
numbers3 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
numbers4 = [1, 2, 3, 4, 5]
numbers5 = numbers4 + numbers3
for i in range(len(numbers5)):
    print(numbers5[i])
print('==============================================')
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
days.sort()
for i in range(len(days)):
    print(days[i])
print('==============================================')
numbers = [1, 2, 3, 4, 5]
numbers.reverse()
for i in range(len(numbers)):
    print(numbers[i])
print('==============================================')
word = 'So Long Week'
for i in range(len(word)):
    print(word[i])
print('==============================================')
sum1 = 0
for i in range(1, 11):
    sum1 += i
print(sum1)
print('==============================================')
for i in range(1, 6):
    for j in range(1, 6):
        print(f'{i} * {j} = {i * j}')
print('==============================================')
for i in range(1, 6):
    print(i ** 2)
