from decimal import Decimal, ROUND_HALF_UP

# Función para manejar valores de dinero con precisión
def money(value):
    return Decimal(value).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

# ==== CLASES DEL SISTEMA ====

class Producto:
    def __init__(self, codigo, nombre, precio, descuento=0):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = money(precio)
        self.descuento = Decimal(descuento)  # porcentaje de descuento (ej. 0.10 = 10%)

class CajaRegistradora:
    def __init__(self):
        self.productos_disponibles = {}
        self.carrito = []

    def agregar_producto_catalogo(self, producto):
        self.productos_disponibles[producto.codigo] = producto

    def escanear_producto(self, codigo):
        if codigo in self.productos_disponibles:
            self.carrito.append(self.productos_disponibles[codigo])
            print(f"✅ {self.productos_disponibles[codigo].nombre} agregado al carrito.")
        else:
            print("❌ Producto no encontrado.")

    def mostrar_subtotal(self):
        subtotal = sum(p.precio for p in self.carrito)
        print(f"\nSubtotal actual: ${subtotal:.2f}\n")

    def finalizar_compra(self):
        if not self.carrito:
            print("❌ No hay productos en el carrito.")
            return

        print("\n=== RESUMEN DE COMPRA ===")
        subtotal = Decimal("0.00")
        total_descuentos = Decimal("0.00")

        for p in self.carrito:
            descuento = p.precio * p.descuento
            total_descuentos += descuento
            subtotal += p.precio
            if p.descuento > 0:
                print(f"{p.nombre} - ${p.precio:.2f} (Descuento {int(p.descuento*100)}%)")
            else:
                print(f"{p.nombre} - ${p.precio:.2f}")

        total = subtotal - total_descuentos

        print("--------------------------")
        print(f"Subtotal:     ${subtotal:.2f}")
        print(f"Descuentos:   -${total_descuentos:.2f}")
        print(f"TOTAL A PAGAR: ${total:.2f}")
        print("--------------------------")

        # Cobro
        pago = Decimal(input("Ingrese el monto con que paga el cliente: $"))
        while pago < total:
            print("Monto insuficiente. Intente nuevamente.")
            pago = Decimal(input("Ingrese el monto con que paga el cliente: $"))
        
        cambio = pago - total
        print(f"Cambio a devolver: ${cambio:.2f}")
        print("✅ Compra finalizada. ¡Gracias por su compra!")
        self.carrito.clear()

# ==== DEMO DEL SISTEMA ====
def main():
    caja = CajaRegistradora()

    # Agregar productos disponibles (ejemplo)
    caja.agregar_producto_catalogo(Producto("001", "Pan", 1200))
    caja.agregar_producto_catalogo(Producto("002", "Leche 1L", 3500, descuento=0.10))
    caja.agregar_producto_catalogo(Producto("003", "Huevos 12u", 9000))
    caja.agregar_producto_catalogo(Producto("004", "Café 500g", 12500, descuento=0.15))

    # ===== MENÚ INTERACTIVO =====
    while True:
        print("\n===== CAJA REGISTRADORA =====")
        print("1. Escanear producto")
        print("2. Mostrar subtotal")
        print("3. Finalizar compra")
        print("4. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            codigo = input("Ingrese el código del producto: ")
            caja.escanear_producto(codigo)
        elif opcion == "2":
            caja.mostrar_subtotal()
        elif opcion == "3":
            caja.finalizar_compra()
        elif opcion == "4":
            print("👋 Saliendo del sistema. ¡Hasta pronto!")
            break
        else:
            print("❌ Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    main()
