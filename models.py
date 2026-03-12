class Food:
    def __init__(self, name: str, price: float, category: str, popularity_rating: float):
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating


class Transaction:
    def __init__(self):
        self.selected_items: list[Food] = []

    def add_item(self, food: Food) -> None:
        self.selected_items.append(food)

    def compute_total(self, customer) -> float:
        return sum(item.price for item in self.selected_items)


class Customer:
    def __init__(self, name: str): # must allowing initalizing list
        self.name = name
        self.purchase_history: list[Transaction] = []

    def verify_user(self) -> bool:
        return len(self.purchase_history) > 0

    def add_to_history(self, transaction: Transaction) -> None:
        self.purchase_history.append(transaction)


class Production:
    def __init__(self):
        self.items: list[Food] = []

    def add_item(self, food: Food) -> None:
        self.items.append(food)

    def filter_by_category(self, category: str) -> list[Food]:
        return [item for item in self.items if item.category == category]
