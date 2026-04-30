# Momento 1 Juan Vanegas

def ejecutar_sistema():
    empleados = []
    salario_minimo = 1300000  # Referencia para los 2 salarios mínimos
    auxilio_transporte = 162000 # Valor aproximado actual
    
    while True:
        print("\n--- SISTEMA DE NÓMINA STARTUP ---")
        print("1. Registrar Empleado")
        print("2. Calcular Nómina")
        print("3. Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre del empleado: ")
            salario_base = float(input("Salario base: "))
            dias_trabajados = int(input("Días trabajados (1-30): "))
            
            # Guardar en lista de diccionarios
            empleado = {
                "nombre": nombre,
                "salario_base": salario_base,
                "dias_trabajados": dias_trabajados
            }
            empleados.append(empleado)
            print(f"Empleado {nombre} registrado con éxito.")

        elif opcion == "2":
            if not empleados:
                print("No hay empleados registrados.")
                continue
            
            print("\n--- RESULTADOS DE NÓMINA ---")
            for emp in empleados:
                # Proporcional según días trabajados
                sueldo_ganado = (emp["salario_base"] / 30) * emp["dias_trabajados"]
                
                # Regla de Negocio: Auxilio de Transporte
                if emp["salario_base"] < (salario_minimo * 2):
                    transporte = (auxilio_transporte / 30) * emp["dias_trabajados"]
                else:
                    transporte = 0
                
                # Deducciones (8%)
                descuento_ley = sueldo_ganado * 0.08
                
                # Total a Pagar
                total_pagar = sueldo_ganado + transporte - descuento_ley
                
                print(f"Empleado: {emp['nombre']}")
                print(f"  > Sueldo devengado: ${sueldo_ganado:,.0f}")
                print(f"  > Auxilio Transporte: ${transporte:,.0f}")
                print(f"  > Deducciones (8%): ${descuento_ley:,.0f}")
                print(f"  > TOTAL NETO: ${total_pagar:,.0f}")
                print("-" * 30)

        elif opcion == "3":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida.")

if __name__ == "_main_":
    ejecutar_sistema()
