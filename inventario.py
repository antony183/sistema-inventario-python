import os

class Producto:
    def __init__(self, codigo, nombre, cantidad, precio):
        self.codigo = codigo
        self.nombre = nombre
        self.cantidad = int(cantidad)
        self.precio = float(precio)

    def to_line(self):
        return f"{self.codigo},{self.nombre},{self.cantidad},{self.precio}"

    @staticmethod
    def from_line(linea):
        partes = linea.strip().split(",")
        if len(partes) != 4:
            raise ValueError("Formato incorrecto")
        return Producto(partes[0], partes[1], partes[2], partes[3])


class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = {}
        self.verificar_y_crear_archivo()
        self.cargar_inventario()

    def verificar_y_crear_archivo(self):
        productos_iniciales = [
            Producto("001", "Laptop", 5, 800.0),
            Producto("002", "Mouse", 10, 15.5),
            Producto("003", "Teclado", 7, 25.0),
            Producto("004", "Monitor", 3, 150.0)
        ]

        try:
            # Si no existe, lo crea
            if not os.path.exists(self.archivo):
                with open(self.archivo, "w", encoding="utf-8") as f:
                    for p in productos_iniciales:
                        f.write(p.to_line() + "\n")
                print("📁 Archivo creado con productos iniciales.")

            # Si existe pero está vacío
            elif os.path.getsize(self.archivo) == 0:
                with open(self.archivo, "w", encoding="utf-8") as f:
                    for p in productos_iniciales:
                        f.write(p.to_line() + "\n")
                print("📁 Archivo estaba vacío. Productos iniciales agregados.")

        except Exception as e:
            print("❌ Error al verificar archivo:", e)

    def cargar_inventario(self):
        try:
            with open(self.archivo, "r", encoding="utf-8") as f:
                for linea in f:
                    if linea.strip():
                        try:
                            producto = Producto.from_line(linea)
                            self.productos[producto.codigo] = producto
                        except ValueError:
                            print("⚠ Línea corrupta ignorada:", linea.strip())

            print(f"✅ Productos cargados: {len(self.productos)}")

        except Exception as e:
            print("❌ Error al cargar inventario:", e)

    def guardar_inventario(self):
        try:
            with open(self.archivo, "w", encoding="utf-8") as f:
                for producto in self.productos.values():
                    f.write(producto.to_line() + "\n")
        except Exception as e:
            print("❌ Error al guardar:", e)

    def añadir_producto(self, codigo, nombre, cantidad, precio):
        if codigo in self.productos:
            print("❌ Producto ya existe.")
            return

        try:
            self.productos[codigo] = Producto(codigo, nombre, cantidad, precio)
            self.guardar_inventario()
            print("✅ Producto añadido correctamente.")
        except ValueError:
            print("❌ Cantidad o precio inválido.")

    def actualizar_producto(self, codigo, cantidad=None, precio=None):
        if codigo not in self.productos:
            print("❌ Producto no encontrado.")
            return

        try:
            if cantidad:
                self.productos[codigo].cantidad = int(cantidad)
            if precio:
                self.productos[codigo].precio = float(precio)

            self.guardar_inventario()
            print("✅ Producto actualizado.")
        except ValueError:
            print("❌ Datos inválidos.")

    def eliminar_producto(self, codigo):
        if codigo in self.productos:
            del self.productos[codigo]
            self.guardar_inventario()
            print("🗑 Producto eliminado.")
        else:
            print("❌ Producto no encontrado.")

    def mostrar_inventario(self):
        if not self.productos:
            print("📦 Inventario vacío.")
            return

        print("\n======= INVENTARIO =======")
        for p in self.productos.values():
            print(f"Código   : {p.codigo}")
            print(f"Nombre   : {p.nombre}")
            print(f"Cantidad : {p.cantidad}")
            print(f"Precio   : ${p.precio:.2f}")
            print("---------------------------")


def menu():
    inventario = Inventario()

    while True:
        print("\n====== SISTEMA DE INVENTARIO ======")
        print("1. Añadir producto")
        print("2. Actualizar producto")
        print("3. Eliminar producto")
        print("4. Mostrar inventario")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            codigo = input("Código: ")
            nombre = input("Nombre: ")
            cantidad = input("Cantidad: ")
            precio = input("Precio: ")
            inventario.añadir_producto(codigo, nombre, cantidad, precio)

        elif opcion == "2":
            codigo = input("Código: ")
            cantidad = input("Nueva cantidad (Enter para omitir): ")
            precio = input("Nuevo precio (Enter para omitir): ")
            cantidad = cantidad if cantidad else None
            precio = precio if precio else None
            inventario.actualizar_producto(codigo, cantidad, precio)

        elif opcion == "3":
            codigo = input("Código: ")
            inventario.eliminar_producto(codigo)

        elif opcion == "4":
            inventario.mostrar_inventario()

        elif opcion == "5":
            print("👋 Saliendo...")
            break

        else:
            print("❌ Opción inválida.")


if __name__ == "__main__":
    menu()
    