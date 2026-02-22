import os

class Producto:
    def __init__(self, nombre, cantidad, precio):
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def __str__(self):
        return f"{self.nombre},{self.cantidad},{self.precio}"


class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = {}
        self.cargar_desde_archivo()

    def cargar_desde_archivo(self):
        try:
            with open(self.archivo, "r") as f:
                for linea in f:
                    nombre, cantidad, precio = linea.strip().split(",")
                    self.productos[nombre] = Producto(
                        nombre, int(cantidad), float(precio)
                    )
            print("Inventario cargado correctamente desde el archivo.")
        except FileNotFoundError:
            print("Archivo no encontrado. Se creará uno nuevo.")
            open(self.archivo, "w").close()
        except PermissionError:
            print("Error: No tienes permisos para acceder al archivo.")
        except Exception as e:
            print(f"Error inesperado al cargar el archivo: {e}")

    def guardar_en_archivo(self):
        try:
            with open(self.archivo, "w") as f:
                for producto in self.productos.values():
                    f.write(str(producto) + "\n")
            print("Cambios guardados exitosamente en el archivo.")
        except PermissionError:
            print("Error: No tienes permisos para escribir en el archivo.")
        except Exception as e:
            print(f"Error inesperado al guardar el archivo: {e}")

    def añadir_producto(self, nombre, cantidad, precio):
        if nombre in self.productos:
            print("El producto ya existe. Use actualizar.")
        else:
            self.productos[nombre] = Producto(nombre, cantidad, precio)
            self.guardar_en_archivo()
            print("Producto añadido correctamente.")

    def actualizar_producto(self, nombre, cantidad, precio):
        if nombre in self.productos:
            self.productos[nombre].cantidad = cantidad
            self.productos[nombre].precio = precio
            self.guardar_en_archivo()
            print("Producto actualizado correctamente.")
        else:
            print("Producto no encontrado.")

    def eliminar_producto(self, nombre):
        if nombre in self.productos:
            del self.productos[nombre]
            self.guardar_en_archivo()
            print("Producto eliminado correctamente.")
        else:
            print("Producto no encontrado.")

    def mostrar_inventario(self):
        if not self.productos:
            print("El inventario está vacío.")
        else:
            print("\n--- Inventario Actual ---")
            for producto in self.productos.values():
                print(
                    f"Nombre: {producto.nombre} | "
                    f"Cantidad: {producto.cantidad} | "
                    f"Precio: ${producto.precio:.2f}"
                )


def menu():
    inventario = Inventario()

    while True:
        print("\n=== SISTEMA DE INVENTARIO ===")
        print("1. Añadir producto")
        print("2. Actualizar producto")
        print("3. Eliminar producto")
        print("4. Mostrar inventario")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre del producto: ")
            cantidad = int(input("Cantidad: "))
            precio = float(input("Precio: "))
            inventario.añadir_producto(nombre, cantidad, precio)

        elif opcion == "2":
            nombre = input("Nombre del producto a actualizar: ")
            cantidad = int(input("Nueva cantidad: "))
            precio = float(input("Nuevo precio: "))
            inventario.actualizar_producto(nombre, cantidad, precio)

        elif opcion == "3":
            nombre = input("Nombre del producto a eliminar: ")
            inventario.eliminar_producto(nombre)

        elif opcion == "4":
            inventario.mostrar_inventario()

        elif opcion == "5":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    menu()
