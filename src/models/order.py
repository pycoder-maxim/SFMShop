from src.models.exceptions import InvalidOrderError, ProductNotFoundError

class Order:
    def __init__(self, user, products=None):
        if not user:
            raise InvalidOrderError("Заказ должен быть привязан к пользователю")
        self.user = user
        self.products = products if products is not None else []
        self.status = "новый"
    
    def add_product(self, product):
        self.products.append(product)
    
    def calculate_total(self):
        total = 0
        for product in self.products:
            total += product.get_total_price()
        return total
    
    def __str__(self):
        products_str = ", ".join([p.name for p in self.products])
        return f"Заказ: {products_str}, Итого: {self.calculate_total()} руб."
