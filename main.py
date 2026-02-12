# Tarea Semana 09: Sistema de Gestión de Inventarios

class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        # Atributos básicos del producto
        self.id_producto = id_producto
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    # Getters (para obtener valores)
    def get_id(self): return self.id_producto

    def get_nombre(self): return self.nombre

    # Setters (para modificar valores)
    def set_cantidad(self, cantidad): self.cantidad = cantidad

    def set_precio(self, precio): self.precio = precio

    def __str__(self):
        return f"ID: {self.id_producto} | Nombre: {self.nombre} | Cantidad: {self.cantidad} | Precio: ${self.precio}"


class Inventario:
    def __init__(self):
        # Lista que almacenará los objetos de la clase Producto
        self.productos = []

    def añadir_producto(self, producto):
        # Verifica que el ID sea único antes de añadir
        if any(p.get_id() == producto.get_id() for p in self.productos):
            print("Error: El ID ya existe.")
        else:
            self.productos.append(producto)
            print("Producto añadido con éxito.")

    def eliminar_producto(self, id_producto):
        # Filtra la lista para quitar el producto con ese ID
        self.productos = [p for p in self.productos if p.get_id() != id_producto]
        print("Operación realizada.")

    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        # Busca el producto por ID y actualiza sus valores
        for p in self.productos:
            if p.get_id() == id_producto:
                if nueva_cantidad is not None: p.set_cantidad(nueva_cantidad)
                if nuevo_precio is not None: p.set_precio(nuevo_precio)
                print("Producto actualizado.")
                return
        print("No se encontró el producto.")

    def buscar_por_nombre(self, nombre):
        # Busca nombres similares en el inventario
        resultados = [p for p in self.productos if nombre.lower() in p.get_nombre().lower()]
        if resultados:
            for p in resultados: print(p)
        else:
            print("No hay coincidencias.")

    def mostrar_todos(self):
        # Muestra todo el contenido del inventario
        if not self.productos:
            print("El inventario está vacío.")
        for p in self.productos: print(p)


def menu():
    mi_inventario = Inventario()

    while True:
        # Interfaz de usuario en consola
        print("\n--- SISTEMA DE GESTIÓN DE INVENTARIOS ---")
        print("1. Añadir Producto")
        print("2. Eliminar Producto")
        print("3. Actualizar Producto")
        print("4. Buscar Producto por nombre")
        print("5. Mostrar Inventario")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            id_p = input("ID único: ")
            nom = input("Nombre: ")
            cant = int(input("Cantidad: "))
            prec = float(input("Precio: "))
            mi_inventario.añadir_producto(Producto(id_p, nom, cant, prec))

        elif opcion == '2':
            id_p = input("ID del producto a eliminar: ")
            mi_inventario.eliminar_producto(id_p)

        elif opcion == '3':
            id_p = input("ID del producto: ")
            c = input("Nueva cantidad (deja vacío si no cambia): ")
            p = input("Nuevo precio (deja vacío si no cambia): ")
            mi_inventario.actualizar_producto(id_p, int(c) if c else None, float(p) if p else None)

        elif opcion == '4':
            nom = input("Nombre a buscar: ")
            mi_inventario.buscar_por_nombre(nom)

        elif opcion == '5':
            mi_inventario.mostrar_todos()

        elif opcion == '6':
            print("Saliendo...")
            break


if __name__ == "__main__":
    menu()
