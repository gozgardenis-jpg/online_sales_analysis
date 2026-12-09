from random import sample

from cart import Cart
from product import Product
from product_manager import ProductManager


def main():
    manager = ProductManager()
    manager.add_product(Product("Laptop Pro", 2500, 6))
    manager.add_product(Product("Mouse", 65, 20))
    manager.add_product(Product("Tastatura", 120, 10))
    manager.add_product(Product("Monitor LED", 750, 4))
    manager.add_product(Product("Casti", 150, 12))

    cart = Cart()
    available_products = []
    for product in manager.products:
        if product.quantity > 0:
            available_products.append(product)

    selected_products = sample(available_products, 3)
    for product in selected_products:
        cart.add_product(product)

    print("Produse in cos")
    cart.display_contents()
    print(f"Total de plata: {cart.total_value():.2f} lei")


if __name__ == "__main__":
    main()
