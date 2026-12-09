from product import Product
from product_manager import ProductManager


def main():
    manager = ProductManager()
    manager.add_product(Product("Laptop Pro", 2500, 6))
    manager.add_product(Product("Mouse", 65, 20))
    manager.add_product(Product("Tastatura", 120, 10))
    manager.add_product(Product("Monitor LED", 750, 4))
    manager.add_product(Product("Casti", 150, 12))


if __name__ == "__main__":
    main()
