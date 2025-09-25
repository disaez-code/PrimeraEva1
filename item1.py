dispositivos = [
    "Router 1801",
    "Router 2901",
    "Router 2911",
    "Router 4321",
    "Router 4331",
    "Switch 2960",
    "Switch 3550",
    "Switch 3560",
    "Switch 9200",
    "Access Point Serie Catalyst 9100",
    "Access Point Serie Catalyst 9800",
    "Access Point Serie Catalyst 4800",
    "WLS Controladora Wireless Cisco 3504"
]


inventario = {}

print("=== Registro de Dispositivos de Red ===")
print("Ingrese la cantidad de dispositivos de red que existen en la empresa.")
print("Para salir del programa en cualquier momento escriba: Salir, S o s.")
print("-------------------------------------------------------------")


while True:
    for dispositivo in dispositivos:
        
        entrada = input(f"Ingrese cantidad para {dispositivo}: ")

        
        if entrada.lower() in ["salir", "s"]:
            print("\nProceso finalizado por el usuario.\n")
            break

        
        if entrada.isdigit():
            inventario[dispositivo] = inventario.get(dispositivo, 0) + int(entrada)
        else:
            print(" Entrada no válida. Debe ser un número entero.")
            continue
    else:
        
        continuar = input("\n¿Desea continuar agregando dispositivos? (S/N): ")
        if continuar.lower() in ["n", "no"]:
            break
        else:
            print("\n--- Continuando con otra ronda de ingreso de dispositivos ---\n")
            continue
    break


print("===============================================")
print("        INFORME FINAL DE DISPOSITIVOS          ")
print("===============================================")

for dispositivo, cantidad in inventario.items():
    print(f"{dispositivo}: {cantidad} unidades")

print("===============================================")
print("Fin del informe. Gracias por usar el sistema.")
