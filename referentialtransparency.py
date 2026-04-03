import datetime
import random

# Завдання 1. Визначення чистоти функцій
balance = 100

def withdraw(amount): # НЕЧИСТА (змінює глобальний стан)
    global balance
    balance -= amount
    return balance

def add(a, b): # ЧИСТА
    return a + b

def log_message(msg): # НЕЧИСТА (побічний ефект - вивід у консоль)
    print(msg)

def get_hour(): # НЕЧИСТА (недетермінована, залежить від часу)
    from datetime import datetime
    return datetime.now().hour



# Завдання 2. Рефакторинг у чисті функції
def calculate_price_pure(price, tax_rate):
    return price * (1 + tax_rate)



# Завдання 3. Functional Core / Imperative Shell
def calculate_total_pure(items):
    """Functional Core: Тільки розрахунки"""
    return sum(items) * 1.2

def process_order_shell(order):
    """Imperative Shell: Взаємодія та логіка"""
    print("Processing order...") 
    return calculate_total_pure(order["items"])



# Завдання 4. Заборонити мутацію
def add_item_immutable(items, item):
    # Повертаємо новий список замість items.append()
    return items + [item]



# Завдання 5. Immutable update
def update_age(user, new_age):
    return {**user, "age": new_age}


# Завдання 6. Сортування без мутації
def sort_numbers_immutable(nums):
    return sorted(nums)


# Завдання 7. Pipeline без мутацій
def run_simple_pipeline(data):
    return [x**2 for x in data if x % 2 == 0]


# Завдання 8 & 9. Referential Transparency
def is_morning_transparent(current_hour):
    """Тепер функція залежить тільки від входу"""
    return current_hour < 12

# Завдання 11. Чистий pipeline обробки даних
def filter_usd(items):
    return [t for t in items if t["currency"] == "USD"]

def convert_to_uah(items, rate):
    return [t["amount"] * rate for t in items]

def total_sum(amounts):
    return sum(amounts)


# Завдання 12. Functional transformation engine
def pipeline(data, steps):
    result = data
    for step in steps:
        result = step(result)
    return result


# Завдання 13. Обробка замовлення
def get_order_sum(items):
    return sum(items)

def apply_discount(total, discount):
    return total * (1 - discount)

def apply_tax(total, tax_rate=0.2):
    return total * (1 + tax_rate)


# Завдання 14. Memoization
def memoize(f):
    cache = {}
    def wrapper(x):
        if x not in cache:
            cache[x] = f(x)
        return cache[x]
    return wrapper

@memoize
def slow_function(x):
    return x * x


# Завдання 15. Immutable state history
class StateHistory:
    def __init__(self, initial_state):
        self.history = [initial_state]

    def update(self, new_state):
        self.history.append(new_state)

    def undo(self):
        if len(self.history) > 1:
            self.history.pop()
        return self.history[-1]


# ПЕРЕВІРКА РОБОТИ (Демонстрація)
if __name__ == "__main__":
    print("--- Running Demos ---")

    # Завдання 5
    user = {"name": "Alice", "age": 25}
    new_user = update_age(user, 26)
    print(f"Task 5 (Immutable): Old {user}, New {new_user}")

    # Завдання 11
    transactions = [
        {"amount": 100, "currency": "USD"},
        {"amount": 200, "currency": "EUR"},
        {"amount": 150, "currency": "USD"},
    ]
    usd_only = filter_usd(transactions)
    uah_values = convert_to_uah(usd_only, 41.5)
    print(f"Task 11 (USD to UAH Sum): {total_sum(uah_values)}")

    # Завдання 12
    data = [1, 2, 3, 4, 5, 6]
    steps = [
        lambda xs: [x for x in xs if x % 2 == 0],
        lambda xs: [x * 10 for x in xs]
    ]
    print(f"Task 12 (Pipeline Engine): {pipeline(data, steps)}")

    # Завдання 15
    sm = StateHistory({"val": 1})
    sm.update({"val": 2})
    sm.update({"val": 3})
    print(f"Task 15 (History Before Undo): {sm.history}")
    sm.undo()
    print(f"Task 15 (History After Undo): {sm.history}")