from db import init_db
from crud import create_item


def menu():
    print("\n--- CRUD de Items ---")
    print("1. Crear item")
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
        elif op == "0":
            break
        else:
            print("Opcion invalida")


if __name__ == "__main__":
    main()