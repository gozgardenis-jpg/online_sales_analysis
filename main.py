from product import Product
from product_manager import ProductManager


def main():
    manager = ProductManager()
    manager.add_product(Product("Laptop", 2500, 5))
    manager.add_product(Product("Mouse", 65, 20))
    manager.add_product(Product("Tastatura", 120, 10))
    manager.add_product(Product("Monitor", 750, 8))
    manager.add_product(Product("Casti", 150, 12))

    print("Produse disponibile")
    manager.display_products()
    manager.display_total_value()


if __name__ == "__main__":
    main()
