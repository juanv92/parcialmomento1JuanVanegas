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

        