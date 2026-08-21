from src.models.exceptions import NegativePriceError, InsufficientStockError


class Product:

    def __init__(self, name, price, quantity):
        self.name = name
        if price < 0:
            raise NegativePriceError("Цена не может быть отрицательной")
        self.price = price
        if quantity < 0:
            raise ValueError("Количество не может быть отрицательным")
        self.quantity = quantity

    def __str__(self):
        return "Товар: " + self.name + ", Цена: " + str(self.price) + " руб., Количество: " + str(self.quantity)

    def __repr__(self):
        return "Product('" + self.name + "', " + str(self.price) + ", " + str(self.quantity) + ")"

    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price

    def __eq__(self, other):
        if not isinstance(other, Product):
            return False
        return self.name == other.name and self.price == other.price

    def sell(self, amount):
        if self.quantity < amount:
            raise InsufficientStockError(
                f"Товара недостаточно. На складе: {self.quantity}, требуется: {amount}"
            )
        self.quantity = self.quantity - amount

    def get_total_price(self):
        return self.price * self.quantity

    def apply_discount(self, discount_percent):
        if discount_percent < 0 or discount_percent > 100:
            raise ValueError("Скидка должна быть от 0 до 100%")

        discounted_price = self.price * (1 - discount_percent / 100)
        return round(discounted_price, 2)

    def check_stock(self, requested_quantity):
        return self.quantity >= requested_quantity

    def update_stock(self, new_quantity):
        if new_quantity < 0:
            raise ValueError("Количество не может быть отрицательным")
        self.quantity = new_quantity
        return self.quantity

    def calculate_shipping(self, distance_km):
        base_rate = 50
        weight_factor = self.quantity * 0.1
        shipping_cost = distance_km * base_rate * (1 + weight_factor)
        return round(shipping_cost, 2)
    def get_category(self):
        """
        Возвращает категорию товара
        
        Returns:
            str: Категория товара
        """
        categories = {
            "Ноутбук": "Электроника",
            "Мышь": "Компьютерные аксессуары",
            "Клавиатура": "Компьютерные аксессуары",
            "Телефон": "Электроника"
        }
        return categories.get(self.name, "Другое")

    def get_total_price(self):
        # объединили обе ветки: скидка 10% + округление до двух знаков
        return round(self.price * self.quantity * 0.9, 2)
