# Usa un diccionario para almacenar descuentos especiales por autor

# Diccionario de descuentos especiales por autor
descuentos_autor = {
    "Autor1": 0.10,  # 10% de descuento
    "Autor2": 0.15,  # 15% de descuento
    "Autor3": 0.05   # 5% de descuento
}

def aplicar_descuento_autor(autor, precio_original):
    """Aplica descuento especial si el autor tiene uno configurado"""
    if autor in descuentos_autor:
        descuento = descuentos_autor[autor]
        precio_con_descuento = precio_original * (1 - descuento)
        return precio_con_descuento, descuento * 100
    else:
        return precio_original, 0

def mostrar_libros_con_descuentos():
    """Muestra todos los libros con sus precios y descuentos aplicados"""
    print("\n=== LIBROS CON DESCUENTOS ESPECIALES ===")
    for libro in Libros:
        precio_original = libro['precio']
        precio_final, porcentaje_descuento = aplicar_descuento_autor(libro['autor'], precio_original)
        
        print(f"\n📚 {libro['titulo']} por {libro['autor']}")
        print(f"   Precio original: ${precio_original:.2f}")
        
        if porcentaje_descuento > 0:
            print(f"   🎉 Descuento especial: {porcentaje_descuento:.0f}%")
            print(f"   💰 Precio final: ${precio_final:.2f}")
        else:
            print(f"   💰 Precio final: ${precio_final:.2f} (sin descuento)")
        
        print(f"   Stock disponible: {libro['cantidad_en_stock']} unidades")

# Mostrar los libros con descuentos aplicados
mostrar_libros_con_descuentos()

# Ejemplo de compra con descuento
print("\n=== EJEMPLO DE COMPRA CON DESCUENTO ===")
libro_ejemplo = Libros[0]  # Libro1 por Autor1
precio_original = libro_ejemplo['precio']
precio_con_descuento, descuento = aplicar_descuento_autor(libro_ejemplo['autor'], precio_original)

print(f"Comprando: {libro_ejemplo['titulo']} por {libro_ejemplo['autor']}")
print(f"Precio original: ${precio_original:.2f}")
print(f"Descuento aplicado: {descuento:.0f}%")
print(f"Precio final: ${precio_con_descuento:.2f}")
print(f"Ahorro: ${precio_original - precio_con_descuento:.2f}")

# Función mejorada de compra que incluye descuentos
def comprar_libros_con_descuento(título, cantidad):
    """Función mejorada que aplica descuentos por autor"""
    for libro in Libros:
        if libro['titulo'] == título:
            if libro['cantidad_en_stock'] >= cantidad:
                precio_original = libro['precio']
                precio_con_descuento, porcentaje_descuento = aplicar_descuento_autor(libro['autor'], precio_original)
                
                libro['cantidad_en_stock'] -= cantidad
                total_compra = precio_con_descuento * cantidad
                
                print(f"Compra realizada: {cantidad} unidades de {título}")
                print(f"Precio unitario original: ${precio_original:.2f}")
                
                if porcentaje_descuento > 0:
                    print(f"Descuento aplicado: {porcentaje_descuento:.0f}%")
                    print(f"Precio unitario con descuento: ${precio_con_descuento:.2f}")
                    print(f"Ahorro por unidad: ${precio_original - precio_con_descuento:.2f}")
                
                print(f"Monto total de la compra: ${total_compra:.2f}")
                return
            else:
                print(f"Error: No hay suficiente stock de {título}")
                return
    else:
        print(f"Error: El libro {título} no existe en el inventario")

# Ejemplo de uso de la función mejorada
print("\n=== EJEMPLO DE COMPRA CON DESCUENTO APLICADO ===")
comprar_libros_con_descuento("Libro2", 2)  