from db import init_db
from crud import create_item, list_items, update_item, delete_item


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
            name = input("Nombre: ")
            price = float(input("Precio: "))
            new_id = create_item(name, price)
            print(f"Item creado con id {new_id}")
        elif op == "2":
            items = list_items()
            if not items:
                print("No hay items registrados")
            for item in items:
                print(f"{item['id']} | {item['name']} | ${item['price']:.2f}")
        elif op == "3":
            item_id = int(input("Id del item a editar: "))
            name = input("Nuevo nombre: ")
            price = float(input("Nuevo precio: "))
            if update_item(item_id, name, price):
                print("Item actualizado")
            else:
                print("No existe un item con ese id")
        elif op == "4":
            item_id = int(input("Id del item a eliminar: "))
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