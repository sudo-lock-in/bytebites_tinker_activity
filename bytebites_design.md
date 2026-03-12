class Customer:
    name: str
    purchase_history: list[Transaction]

    def verify_user() -> bool: ...
    def add_to_history(transaction: Transaction) -> None: ...


class Food:
    name: str
    price: float
    category: str
    popularity_rating: float


class Production:
    items: list[Food]

    def add_item(food: Food) -> None: ...
    def filter_by_category(category: str) -> list[Food]: ...


class Transaction:
    selected_items: list[Food]

    def add_item(food: Food) -> None: ...
    def compute_total(customer: Customer) -> float: ...


# Relationships:
# Customer 1 ---> 0..* Transaction  (has purchase history)
# Transaction 1 ---> 1..* Food      (contains selected items)
# Production 1 ---> 0..* Food       (manages all food items)
