from product import Product


class Cart:
    def __init__(self):
        self.cart_items = []

    def add_product(self, product):
        if product.quantity == 0:
            raise ValueError("Produsul nu este in stoc.")

        for item in self.cart_items:
            if item.name == product.name and item.price == product.price:
                if item.quantity >= product.quantity:
                    raise ValueError("Stoc insuficient.")
                item.update_quantity(item.quantity + 1)
                return

        self.cart_items.append(Product(product.name, product.price, 1))

    def total_value(self):
        total = 0
        for item in self.cart_items:
            total += item.price * item.quantity
        return total

    def display_contents(self):
        for item in self.cart_items:
            item.display_info()
