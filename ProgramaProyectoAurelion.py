# -*- coding: utf-8 -*-
# Programa: Visor de Documentacion - Proyecto Aurelion
# Autor: Alejandra Vera
# Versión: 1.2
# Fecha: Octubre 2025

# ======================================
# FUNCION PARA IMPRIMIR SECCIONES
# ======================================

def imprimir_seccion(op):
    if op == 1:
        print("""
=====================================
DESCRIPCIÓN GENERAL
=====================================

TEMA:
Análisis de ventas y comportamiento de clientes en una tienda minorista.

PROBLEMA:
Las tiendas tienen la información en distintas planillas (clientes, productos, ventas y detalles) 
y no pueden analizar fácilmente el rendimiento ni el comportamiento de los clientes.

SOLUCIÓN:
Desarrollar un programa que unifique esas tablas y permita consultar la documentación
de cada una para facilitar futuros análisis y automatizaciones.
""")
        
    elif op == 3:
        print("""
=====================================
PSEUDOCÓDIGO DEL PROGRAMA
=====================================

Inicio
    Crear variables con textos
    Mostrar opciones al usuario
        1. Descripciones de Tema, Fuente, Problema y Solución
        2. Ver tablas de referencia
            1. Clientes
            2. Productos
            3. Ventas
            4. Detalle
            5. Volver
        3. Ver estructura tablas (columnas, tipo, escala)
        4. Ver información del programa
        5. Sugerencias y mejoras de Copilot
        6. Salir
    Leer opción
    Si opción == 1..6 imprimir texto asociado 
    Si opción == 7 romper ciclo 
Fin 
""")
        
    elif op == 4:
        print("""
=====================================
DIAGRAMA DE FLUJO (Representación textual)
=====================================

[Inicio]
   ↓
[Crear variables con textos]
   ↓
[Mostrar menú principal]
   ↓
¿Opción seleccionada?
   ↓
 ┌──────────────────────────────────────────────────────────┐
 │ (1) Descripción general (Tema, Fuente, Problema, Solución)│
 │ (2) Submenú - Tablas: Clientes, Productos, Ventas, Detalle│
 │ (3) Ver estructura de tablas                              │
 │ (4) Ver información del programa                          │
 │ (5) Sugerencias y mejoras con Copilot                     │
 │ (6) Salir / Fin                                           │
 └──────────────────────────────────────────────────────────┘
   ↓
[Fin del programa]
""")

    elif op == 5:
        print("""
=====================================
SUGERENCIAS Y MEJORAS
=====================================

- Incluir carga automática de archivos Excel.
- Mostrar estadísticas simples de ventas.
- Exportar informes a PDF o CSV.
- Agregar gráficos de ventas por categoría.
- Incorporar funciones de análisis predictivo.
""")


# ======================================
# VARIABLES DE TEXTO
# ======================================

descripcion_general = """
INFORMACION GENERAL:
TEMA:
Análisis de ventas y comportamiento de clientes en una tienda minorista.

PROBLEMA:
Las tiendas tienen la información en distintas planillas (clientes, productos, ventas y detalles) 
y no pueden analizar fácilmente el rendimiento ni el comportamiento de los clientes.

SOLUCION:
Desarrollar un programa que unifique esas tablas y permita consultar la documentación
de cada una para facilitar futuros análisis y automatizaciones.
"""

estructura = """
Estructura de las tablas:
- CLIENTES: id_cliente, nombre_cliente, email, ciudad, fecha_alta
- PRODUCTOS: id_producto, nombre_producto, categoria, precio_unitario
- VENTAS: id_venta, fecha, id_cliente, medio_pago
- DETALLE_VENTAS: id_venta, id_producto, cantidad, precio_unitario, importe
"""

informacion_programa = """
INFORMACION DEL PROGRAMA:
Este programa fue desarrollado en Python como parte del proyecto Aurelion.
Su función es servir como visor de documentación de las tablas del sistema de ventas.
"""

clientes = """
Tabla: CLIENTES
| id_cliente | nombre_cliente | email | ciudad | fecha_alta |
"""

productos = """
Tabla: PRODUCTOS
| id_producto | nombre_producto | categoria | precio_unitario |
"""

ventas = """
Tabla: VENTAS
| id_venta | fecha | id_cliente | medio_pago |
"""

detalleVentas = """
Tabla: DETALLE_VENTAS
| id_venta | id_producto | cantidad | precio_unitario | importe |
"""

todas = clientes + productos + ventas + detalleVentas


# ======================================
# FUNCIONES DE MENÚ
# ======================================

def mostrar_tablas():
    """Submenú para mostrar las tablas de referencia"""
    while True:
        print("\n=== TABLAS DE REFERENCIA ===")
        print("1. Clientes")
        print("2. Productos")
        print("3. Ventas")
        print("4. Detalle de ventas")
        print("5. Todas")
        print("6. Volver al menú principal")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            print(clientes)
        elif opcion == "2":
            print(productos)
        elif opcion == "3":
            print(ventas)
        elif opcion == "4":
            print(detalleVentas)
        elif opcion == "5":
            print(todas)
        elif opcion == "6":
            break
        else:
            print("Opción inválida. Intente nuevamente.")
        input("\nPresione Enter para continuar...")


def menu_principal():
    """Menú principal del programa"""
    while True:
        print("\n=== MENU PRINCIPAL ===")
        print("1. Descripción general (Tema, Fuente, Problema, Solución)")
        print("2. Ver tablas de referencia")
        print("3. Ver estructura / pseudocódigo")
        print("4. Ver diagrama de flujo")
        print("5. Sugerencias y mejoras con Copilot")
        print("6. Salir")

        opcion = input("Ingrese una opción: ").strip()

        if opcion == "1":
            imprimir_seccion(1)
            input("\nPresione Enter para volver al menú principal...")
        elif opcion == "2":
            mostrar_tablas()
        elif opcion == "3":
            imprimir_seccion(3)
            input("\nPresione Enter para volver al menú principal...")
        elif opcion == "4":
            imprimir_seccion(4)
            input("\nPresione Enter para volver al menú principal...")
        elif opcion == "5":
            imprimir_seccion(5)
            input("\nPresione Enter para volver al menú principal...")
        elif opcion == "6":
            print("\nGracias por usar el programa. ¡Hasta luego!\n")
            break
        else:
            print("Opción inválida. Por favor ingrese un número del 1 al 6.")


# ======================================
# EJECUCIÓN PRINCIPAL
# ======================================

if __name__ == "__main__":
    try:
        menu_principal()
    except KeyboardInterrupt:
        print("\n\nPrograma interrumpido por el usuario. Cerrando...\n")

