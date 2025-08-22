#Daniel Andrade - 8vo Semestre - Sistemas Expertos
def diagnosticar():
    while True:
        print("\nSistema de Diagnóstico Automotriz")
        print("Escribe 'salir' en cualquier momento para terminar el diagnóstico.\n")

        arranca = input("¿El auto arranca? (si/no): ").strip().lower()
        if arranca == "salir":
            print("Saliendo del sistema de diagnóstico. ¡Hasta luego!")
            break

        if arranca == "no":
            luces = input("¿Las luces del tablero están encendidas? (si/no): ").strip().lower()
            if luces == "salir":
                print("Saliendo del sistema de diagnóstico. ¡Hasta luego!")
                break

            if luces == "no":
                print("🛠️ Posible causa: batería descargada.")
            elif luces == "si":
                print("🛠️ Posible causa: fallo en el motor de arranque.")
            else:
                print("❗ Respuesta no reconocida para las luces del tablero.")

        elif arranca == "si":
            se_apaga = input("¿El auto se apaga al acelerar? (si/no): ").strip().lower()
            if se_apaga == "salir":
                print("Saliendo del sistema de diagnóstico. ¡Hasta luego!")
                break

            if se_apaga == "si":
                print("🛠️ Posible causa: problema en el suministro de combustible.")
            elif se_apaga == "no":
                humo = input("¿Sale humo del escape? (si/no): ").strip().lower()
                if humo == "salir":
                    print("Saliendo del sistema de diagnóstico. ¡Hasta luego!")
                    break

                if humo == "si":
                    color_humo = input("¿De qué color es el humo? (negro/blanco): ").strip().lower()
                    if color_humo == "salir":
                        print("Saliendo del sistema de diagnóstico. ¡Hasta luego!")
                        break

                    if color_humo == "negro":
                        print("🛠️ Posible causa: mezcla rica de combustible.")
                    elif color_humo == "blanco":
                        print("🛠️ Posible causa: falla en la junta de culata.")
                    else:
                        print("❗ Color de humo no reconocido.")
                elif humo == "no":
                    print("✅ No se detectaron fallas con los síntomas proporcionados.")
                else:
                    print("❗ Respuesta no válida sobre el humo del escape.")
            else:
                print("❗ Respuesta no válida sobre si se apaga al acelerar.")
        else:
            print("❗ Respuesta no válida. Por favor responde con 'si' o 'no'.")

        # Preguntar si desea continuar o salir
        continuar = input("\n¿Deseas realizar otro diagnóstico? (si/no): ").strip().lower()
        if continuar != "si":
            print("Saliendo del sistema de diagnóstico. ¡Hasta luego!")
            break

# Ejecutar el sistema
diagnosticar()
