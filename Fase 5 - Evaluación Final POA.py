# Universidad Nacional Abierta y a Distancia - UNAD
# Estudiante: Norely Jimena Montenegro Chavez
# Grupo: 656
# Tutor: José Gerli Lara Anaya
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Problema 3 - Reabastecimiento de inventarios

# Matriz de artículos de papelería
inventario = [
    ["A001", "Cuadernos", 12, 30],
    ["A002", "Lapiceros", 45, 40],
    ["A003", "Marcadores", 8, 20],
    ["A004", "Carpetas", 25, 25],
    ["A005", "Borradores", 6, 15]
]

# Función para calcular la cantidad a solicitar
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Presentación del programa
print("=" * 65)
print("      SISTEMA DE REABASTECIMIENTO DE INVENTARIOS")
print("       Norely Jimena Montenegro Chavez")
print("                   Grupo 656")
print("=" * 65)

total_unidades = 0
articulos_pendientes = 0

print(f"{'Código':<8}{'Artículo':<15}{'Actual':<10}"
      f"{'Mínimo':<10}{'Pedido':<10}")
print("-" * 65)

# Recorrido de la matriz de inventario
for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    total_unidades += cantidad

    if cantidad > 0:
        articulos_pendientes += 1

    print(f"{codigo:<8}{nombre:<15}{stock_actual:<10}"
          f"{stock_minimo:<10}{cantidad:<10}")

# Resumen de resultados
print("-" * 65)
print("RESUMEN DEL INVENTARIO")
print("Total de artículos evaluados:", len(inventario))
print("Artículos que requieren pedido:", articulos_pendientes)
print("Artículos con stock suficiente:",
      len(inventario) - articulos_pendientes)
print("Total de unidades a solicitar:", total_unidades)
print("=" * 65)
print("Proceso finalizado correctamente.")