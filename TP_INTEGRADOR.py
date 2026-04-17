#EJERCICIO 1

# 1. Pedir nombre del cliente (validar que no sea vacío y solo letras)
nombre = input("Cliente: ")
while not nombre.isalpha():
    print("Error: El nombre debe contener solo letras y no estar vacío.")
    nombre = input("Cliente: ")

# 2. Pedir cantidad de productos
cant_input = input("Cantidad de productos: ")
while not (cant_input.isdigit() and int(cant_input) > 0):
    print("Error: Ingrese un número entero mayor a 0.")
    cant_input = input("Cantidad de productos: ")

cantidad = int(cant_input)

# Variables para acumuladores
total_sin_desc = 0
total_con_desc = 0

# 3. Procesar cada producto
for i in range(1, cantidad + 1):
    # Validar precio
    precio_input = input(f"Producto {i} - Precio: ")
    while not precio_input.isdigit():
        print("Error: Ingrese un precio válido (número entero).")
        precio_input = input(f"Producto {i} - Precio: ")
    
    precio = int(precio_input)
    total_sin_desc += precio

    # Validar descuento
    tiene_desc = input("Descuento (S/N): ").lower()
    while tiene_desc not in ['s', 'n']:
        print("Error: Ingrese 'S' para Sí o 'N' para No.")
        tiene_desc = input("Descuento (S/N): ").lower()

    # Aplicar descuento
    if tiene_desc == 's':
        precio_final = precio * 0.90
    else:
        precio_final = precio
    
    total_con_desc += precio_final

# 4. Cálculos finales y salida
ahorro = total_sin_desc - total_con_desc
promedio = total_con_desc / cantidad

print(f"\nTotal sin descuentos: ${total_sin_desc}")
print(f"Total con descuentos: ${total_con_desc:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")


# EJERCICIO 2

# 1. Definir credenciales fijas
usuario_db = "alumno"
clave_db = "python123"
intentos = 0
bloqueado = False

# 2. Control de intentos (Login)
while intentos < 3:
    print(f"Intento {intentos + 1}/3")
    user_input = input("Usuario: ")
    pass_input = input("Clave: ")

    if user_input == usuario_db and pass_input == clave_db:
        print("Acceso concedido.")
        break
    else:
        print("Error: credenciales inválidas.\n")
        intentos += 1
else:
    # 3. Si falla 3 veces
    print("Cuenta bloqueada")
    bloqueado = True

# 4. Menú repetitivo
if not bloqueado:
    while True:
        print("\n1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
        opcion = input("Opción: ")

        # 5. Validación del menú
        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
            continue
        
        opcion = int(opcion)
        if opcion < 1 or opcion > 4:
            print("Error: opción fuera de rango.")
            continue

        # Lógica de las opciones
        if opcion == 1:
            print("Estado: Inscripto")
        
        elif opcion == 2:
            nueva_clave = input("Nueva clave: ")
            # Validación de longitud y coincidencia
            if len(nueva_clave) < 6:
                print("Error: mínimo 6 caracteres.")
            else:
                confirmacion = input("Confirme su clave: ")
                if nueva_clave == confirmacion:
                    clave_db = nueva_clave
                    print("Clave cambiada con éxito.")
                else:
                    print("Error: las claves no coinciden.")
        
        elif opcion == 3:
            print("Frase del día: 'El éxito es la suma de pequeños esfuerzos repetidos día tras día.'")
        
        elif opcion == 4:
            print("Saliendo del sistema...")
            break


#EJERCICIO 3

# Variables de los turnos (inicializadas vacías)
lunes1 = lunes2 = lunes3 = lunes4 = ""
martes1 = martes2 = martes3 = ""

# 1. Pedir nombre del operador
operador = input("Nombre del operador: ")
while not operador.isalpha():
    operador = input("Nombre inválido. Ingrese solo letras: ")

opcion = ""
while opcion != "5":
    print(f"\n--- SISTEMA DE TURNOS (Operador: {operador}) ---")
    print("1. Reservar turno\n2. Cancelar turno\n3. Ver agenda del día\n4. Ver resumen general\n5. Cerrar sistema")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        dia = input("Elija día (1=Lunes, 2=Martes): ")
        if dia == "1" or dia == "2":
            paciente = input("Nombre del paciente: ")
            while not paciente.isalpha():
                paciente = input("Nombre inválido. Use solo letras: ")

            if dia == "1":
                # Verificar si ya existe en el día
                if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                    print("Error: El paciente ya tiene un turno este día.")
                # Guardar en primer espacio libre
                elif lunes1 == "": lunes1 = paciente
                elif lunes2 == "": lunes2 = paciente
                elif lunes3 == "": lunes3 = paciente
                elif lunes4 == "": lunes4 = paciente
                else: print("Agenda llena para el Lunes.")
            else:
                if paciente == martes1 or paciente == martes2 or paciente == martes3:
                    print("Error: El paciente ya tiene un turno este día.")
                elif martes1 == "": martes1 = paciente
                elif martes2 == "": martes2 = paciente
                elif martes3 == "": martes3 = paciente
                else: print("Agenda llena para el Martes.")
        else:
            print("Opción de día inválida.")

    elif opcion == "2":
        dia = input("Elija día (1=Lunes, 2=Martes): ")
        paciente = input("Nombre del paciente a cancelar: ")
        if dia == "1":
            if lunes1 == paciente: lunes1 = ""
            elif lunes2 == paciente: lunes2 = ""
            elif lunes3 == paciente: lunes3 = ""
            elif lunes4 == paciente: lunes4 = ""
            else: print("Paciente no encontrado.")
        elif dia == "2":
            if martes1 == paciente: martes1 = ""
            elif martes2 == paciente: martes2 = ""
            elif martes3 == paciente: martes3 = ""
            else: print("Paciente no encontrado.")

    elif opcion == "3":
        dia = input("Ver agenda (1=Lunes, 2=Martes): ")
        if dia == "1":
            print(f"Turno 1: {lunes1 if lunes1 != '' else '(libre)'}")
            print(f"Turno 2: {lunes2 if lunes2 != '' else '(libre)'}")
            print(f"Turno 3: {lunes3 if lunes3 != '' else '(libre)'}")
            print(f"Turno 4: {lunes4 if lunes4 != '' else '(libre)'}")
        elif dia == "2":
            print(f"Turno 1: {martes1 if martes1 != '' else '(libre)'}")
            print(f"Turno 2: {martes2 if martes2 != '' else '(libre)'}")
            print(f"Turno 3: {martes3 if martes3 != '' else '(libre)'}")

    elif opcion == "4":
        # Contar ocupados Lunes
        occ_l = 0
        if lunes1 != "": occ_l += 1
        if lunes2 != "": occ_l += 1
        if lunes3 != "": occ_l += 1
        if lunes4 != "": occ_l += 1
        
        # Contar ocupados Martes
        occ_m = 0
        if martes1 != "": occ_m += 1
        if martes2 != "": occ_m += 1
        if martes3 != "": occ_m += 1

        print(f"Lunes: {occ_l} ocupados, {4 - occ_l} disponibles.")
        print(f"Martes: {occ_m} ocupados, {3 - occ_m} disponibles.")
        
        if occ_l > occ_m: print("El día con más turnos es el Lunes.")
        elif occ_m > occ_l: print("El día con más turnos es el Martes.")
        else: print("Hay empate en la cantidad de turnos.")

print("Sistema cerrado.")
    

#EJERCICIO 4

# Variables iniciales
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidos = 0  # Contador para la regla anti-spam

# Validación de nombre (solo letras)
nombre_agente = input("Ingrese el nombre del agente: ")
while not nombre_agente.isalpha():
    print("Error: El nombre solo debe contener letras.")
    nombre_agente = input("Ingrese el nombre del agente: ")

print(f"\n--- Bienvenido Agente {nombre_agente} ---")

# Bucle principal del juego
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not alarma:
    print(f"\nESTADO: Energía: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas}/3")
    print(f"Código parcial: [{codigo_parcial}]")
    print("1. Forzar cerradura (Costo: -20 energía, -2 tiempo)")
    print("2. Hackear panel (Costo: -10 energía, -3 tiempo)")
    print("3. Salir del juego")
    
    opcion = input("Seleccione una acción: ")
    while not opcion.isdigit() or opcion not in ["1", "2", "3"]:
        print("Opción inválida. Ingrese 1, 2 o 3.")
        opcion = input("Seleccione una acción: ")
    
    if opcion == "1":
        # Costos de la acción
        energia -= 20
        tiempo -= 2
        forzar_seguidos += 1
        
        # Regla Anti-Spam (3 veces seguidas)
        if forzar_seguidos == 3:
            print("¡CRAC! La cerradura se trabó por forzar repetidamente.")
            alarma = True
        else:
            # Riesgo de alarma si energía < 40
            if energia < 40:
                print("RIESGO DE ALARMA: El cansancio te hace ruidoso.")
                num_riesgo = input("Elija un número de seguridad (1-3): ")
                while not num_riesgo.isdigit() or num_riesgo not in ["1", "2", "3"]:
                    num_riesgo = input("Error. Elija 1, 2 o 3: ")
                
                if num_riesgo == "3":
                    alarma = True
                    print("¡Activaste los sensores de vibración!")
            
            # Si no saltó la alarma, abre cerradura
            if not alarma:
                cerraduras_abiertas += 1
                print("¡Cerradura forzada con éxito!")

    elif opcion == "2":
        # Hackear panel
        forzar_seguidos = 0 # Corta la racha de forzar
        energia -= 10
        tiempo -= 3
        
        print("Hackeando...")
        for i in range(1, 5):
            print(f"Paso {i} del sistema de seguridad...")
            codigo_parcial += "A"
        
        # Validación de apertura por código
        if len(codigo_parcial) >= 8:
            if cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                codigo_parcial = "" # Reinicia el código tras abrir
                print("¡Sistema vulnerado! Una cerradura se abrió automáticamente.")
            else:
                print("Código completo, pero todas las cerraduras están abiertas.")

    elif opcion == "3":
        print("Misión abortada por el agente.")
        break

# Resultados finales
print("\n--- FIN DE LA MISIÓN ---")
if cerraduras_abiertas >= 3:
    print(f"¡FELICITACIONES AGENTE {nombre_agente.upper()}! La bóveda está abierta.")
elif alarma:
    print("MISIÓN FALLIDA: La alarma está sonando. ¡Corré!")
elif energia <= 0 or tiempo <= 0:
    print("MISIÓN FALLIDA: Te quedaste sin recursos (energía o tiempo).")

    #EJERCICIO 5

    # --- PASO 1: Configuración del Personaje ---
nombre_valido = False
while not nombre_valido:
    nombre = input("Ingresá el nombre de tu Gladiador: ")
    if nombre.isalpha():
        nombre_valido = True
    else:
        print("Error: Solo se permiten letras.")

# --- PASO 2: Inicialización de Estadísticas ---
hp_gladiador = 100
hp_enemigo = 100
pociones = 3
danio_pesado = 15
danio_enemigo = 12
multiplicador_critico = 1.5 # Float
juego_activo = True         # Boolean
turno_gladiador = True      # Boolean

print(f"\n¡Bienvenido {nombre} a la Arena! El combate comienza.\n")

# --- PASO 3: Ciclo de Combate ---
while hp_gladiador > 0 and hp_enemigo > 0:
    if turno_gladiador:
        print(f"--- TURNO DE {nombre.upper()} ---")
        print(f"HP: {hp_gladiador} | Enemigo HP: {hp_enemigo} | Pociones: {pociones}")
        print("Acciones: 1. Ataque Pesado | 2. Poción de Vida")
        
        # Validación estricta de opción numérica
        opcion_valida = False
        while not opcion_valida:
            opcion = input("Elegí tu acción (1 o 2): ")
            if opcion.isdigit():
                if opcion == "1" or opcion == "2":
                    opcion_valida = True
                else:
                    print("Error: Elegí 1 o 2.")
            else:
                print("Error: Ingresá un número válido.")

        # Lógica de combate del Gladiador
        if opcion == "1":
            # Ejemplo de uso de Float para daño crítico
            ataque_final = danio_pesado * multiplicador_critico
            hp_enemigo -= int(ataque_final)
            print(f"¡Golpe crítico! Causaste {ataque_final} de daño.")
        elif opcion == "2":
            if pociones > 0:
                hp_gladiador += 20
                pociones -= 1
                print("Usaste una poción. Recuperaste 20 HP.")
            else:
                print("¡No te quedan pociones! Perdiste el turno intentando buscar una.")
        
        turno_gladiador = False # Cambio de turno
    
    else:
        print("\n--- TURNO DEL ENEMIGO ---")
        hp_gladiador -= danio_enemigo
        print(f"El enemigo te golpea por {danio_enemigo} de daño.")
        turno_gladiador = True # Cambio de turno
    
    print("-" * 30)

# --- RESULTADO FINAL ---
if hp_gladiador > 0:
    print(f"¡VICTORIA! {nombre} ha sobrevivido a la Arena.")
else:
    print("DERROTA... Tu sangre ha quedado en la arena.")
    