def leer_ventas():
    return [120.0, 50.5, 300.0, 89.9, 40.0]

def validar_montos(montos):
    return [m for m in montos if m >= 0]


def generar_reporte(montos):
    total = sum(montos)
    cantidad = len(montos)
    promedio = total / cantidad if cantidad > 0 else 0
    maximo = max(montos) if montos else 0
    minimo = min(montos) if montos else 0
    return {
        "total": total,
        "cantidad": cantidad,
        "promedio": promedio,
        "max": maximo,
        "min": minimo
    }


if __name__ == "__main__":
    ventas = leer_ventas()
    ventas = validar_montos(ventas)
    reporte = generar_reporte(ventas)
    print("REPORTE:", reporte)
