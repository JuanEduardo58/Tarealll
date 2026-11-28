from db import init_db
from crud import create_item, list_items, update_item, delete_item


def read_name(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("El nombre no puede estar vacio")


def read_price(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("El precio no puede ser negativo")
                continue
            return value
        except ValueError:
            print("Precio invalido, escribe un numero")


def read_id(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Id invalido, escribe un numero entero")


def menu():
    print("\n--- CRUD de Items ---")
    print("1. Crear item")
    print("2. Listar items")
    print("3. Editar item")
    print("4. Eliminar item")
    print("0. Salir")
    return input("Opcion: ")


def main():
    init_db()
    while True:
        op = menu()
        if op == "1":
            name = read_name("Nombre: ")
            price = read_price("Precio: ")
            new_id = create_item(name, price)
            print(f"Item creado con id {new_id}")
        elif op == "2":
            items = list_items()
            if not items:
                print("No hay items registrados")
            for item in items:
                print(f"{item['id']} | {item['name']} | ${item['price']:.2f}")
        elif op == "3":
            item_id = read_id("Id del item a editar: ")
            name = read_name("Nuevo nombre: ")
            price = read_price("Nuevo precio: ")
            if update_item(item_id, name, price):
                print("Item actualizado")
            else:
                print("No existe un item con ese id")
        elif op == "4":
            item_id = read_id("Id del item a eliminar: ")
            if delete_item(item_id):
                print("Item eliminado")
            else:
                print("No existe un item con ese id")
        elif op == "0":
            break
        else:
            print("Opcion invalida")


if __name__ == "__main__":
    main()