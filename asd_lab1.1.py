class OctalStack:
    def __init__(self, capacity):
        self.stack = []
        self.capacity = capacity

    def is_full(self):
        return len(self.stack) == self.capacity

    def is_empty(self):
        return len(self.stack) == 0

    def push(self, number):
        if self.is_full():
            print("Помилка: Стек переповнений!")
            return False
        
        if not isinstance(number, int) or number < 0:
            print(f"Помилка: '{number}' не є цілим додатним числом.")
            return False

        octal_string = oct(number)[2:]
        self.stack.append(octal_string)
        print(f"Додано число {number} як вісімковий рядок '{octal_string}'")
        return True

    def pop(self):
        if self.is_empty():
            print("Помилка: Стек порожній!")
            return None
        
        removed_item = self.stack.pop()
        print(f"Видалено елемент: '{removed_item}'")
        return removed_item

    def display(self):
        print(f"Вміст стека (Bottom -> Top): {self.stack}")

my_stack = OctalStack(capacity=5)

print("--- Вставка елементів ---")
my_stack.push(8)
my_stack.push(64)
my_stack.push(15)
my_stack.display()

print("\n--- Видалення елементів ---")
my_stack.pop()
my_stack.display()
my_stack.pop()
my_stack.display()