
#Ejercicio 1— “Caja del Kiosco”
nombre_cliente = input("Ingresa tu nombre: ")
while not nombre_cliente.isalpha():
    print("ERROR: Ingreso un dato no valido, vuelve a intentarlo.")
    nombre_cliente = input("Ingresa tu nombre: ")
else:
    cantidad_productos = input("Ingrese la cantidad de productos a comprar: ")
    while not cantidad_productos.isdigit():
        print("ERROR: Ingreso un dato no valido, vuelve a intentarlo. ")
        cantidad_productos = input("Ingrese la cantidad de productos a comprar: ")
    else:
        cantidad_productos_int = int(cantidad_productos)
        while cantidad_productos_int <=0:
            print("ERROR: Ingreso un numero menor o igual a 0, vuelve a intentarlo:")
            cantidad_productos = input("Ingrese la cantidad de productos a comprar: ")
            cantidad_productos_int = int(cantidad_productos)
        else:
            print(f"Cliente:{nombre_cliente}")
            print(f"Cantidad de productos: {cantidad_productos_int}")
            total_sin_descuento = 0
            total_con_descuento = 0
            ahorro_total = 0
            promedio_por_producto = 0
            for producto in range(cantidad_productos_int):
                precio_producto = input(f"Producto:{producto + 1} Precio: ")
                while not precio_producto.isdigit():
                    print("ERROR: Ingreso un dato no valido, vuelve a intentarlo.")
                    precio_producto = input(f"Producto:{producto + 1} Precio: ")
                else:
                    precio_producto_int = int(precio_producto)
                    descuento_producto = input("Tiene descuento?(S/N): ").lower()
                    while descuento_producto != "s" and descuento_producto != "n":
                        print("ERROR: Solo se acepta S o N, vuelve a intentarlo: ")
                        descuento_producto = input("Tiene descuento?(S/N): ").lower()
                    else:
                        if descuento_producto == "n":
                            total_sin_descuento = total_sin_descuento + precio_producto_int
                            total_con_descuento = total_con_descuento + precio_producto_int
                        else:
                            descuento = precio_producto_int * 0.10
                            precio_final = precio_producto_int - descuento          
                            total_con_descuento = total_con_descuento + precio_final
                            total_sin_descuento = total_sin_descuento + precio_producto_int
            ahorro_total = total_sin_descuento - total_con_descuento   
            promedio_por_producto = total_con_descuento / cantidad_productos_int             
            print(f"Total sin descuentos: {total_sin_descuento}$")
            print(f"Total con descuentos: {total_con_descuento:.2f}$")
            print(f"Total con ahorro: {ahorro_total:.2f}$")
            print(f"Total de promedio por producto: {promedio_por_producto:.2f}$ ")


#Ejercicio 2  — “Acceso al Campus y Menú Seguro”
usuario_correcto = "alumno"
clave_correcta = "python123"
intentos = 3
bandera = True
for intento in range(3):
    usuario = input("Ingresa tu usuario: ")
    clave = input("Ingresa tu clave: ")
    intentos -= 1
    if usuario != usuario_correcto or clave != clave_correcta:
        print(f"ERROR: Usuario y clave incorrectos, te quedan {intentos} intentos: ")
        if intentos == 0:
            print("Intentos agotados, cuenta bloqueada")
            break
    else:
        while bandera:
            print("MENU")
            print("1. Ver estado de inscripción (mostrar “Inscripto”)") 
            print("2. Cambiar clave (pedir nueva clave y confirmación; deben coincidir) ")
            print("3. Mostrar mensaje motivacional (1 frase) ")  
            print("4. Salir")
            menu = input("ingresa una opcion: ")
            while not menu.isdigit():
                print("ERROR: Ingreso un dato no valido, vuelve a intentarlo. ")
                menu = input("ingresa una opcion: ")
            else:
                menu_int = int(menu)
                while menu_int > 4 or menu_int < 1:
                    print("ERROR: Solo se aceptan numeros del 1-4, vuelve a intentarlo: ")
                    menu = input("ingresa una opcion: ")
                    menu_int = int(menu)
                else:
                    if menu_int == 4:
                        print("Salir")
                        print("Saliendo del programa...")
                        print("La sesion ha finalizado con exito")
                        bandera = False
                    elif menu_int == 3:
                        print("Mostrar mensaje motivacional")
                        print("¡Vos podés lograrlo, seguí adelante!")
                    elif menu_int == 2:
                        print("Cambiar clave")
                        nueva_clave = input("Ingresa la nueva clave: ")
                        while len(nueva_clave) < 6:
                            print("ERROR: La nueva clave debe tener mínimo 6 caracteres")
                            nueva_clave = input("Ingresa la nueva clave: ")
                        confirmar_clave = input("Confirmar clave: ")
                        while confirmar_clave != nueva_clave:
                            print("Error: las claves no coinciden.")
                            confirmar_clave = input("Confirmar clave: ")
                        clave_correcta = nueva_clave
                        print("Clave actualizada con éxito.")
                    elif menu_int == 1:
                        print("Ver estado de inscripción")
                        print("Inscripto")
        break


#Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""
nombre_operador = input("Ingresa nombre del operador: ")
while not nombre_operador.isalpha():
    print("ERROR: Ingreso un dato no valido, vuelve a intentarlo.")
    nombre_operador = input("Ingresa nombre del operador: ")
else:
    while True:
        print("MENU")
        print("1. Reservar turno")
        print("2. Cancelar turno")
        print("3. Ver agenda del día")
        print("4. Ver resumen general")
        print("5. Cerrar sistema")
        opcion_menu = input("Ingrese una opcion: ")
        while not opcion_menu.isdigit():
            print("ERROR: Ingreso un dato no valido, vuelve a intentarlo. ")
            opcion_menu = input("Ingrese una opcion: ")
        else:
            opcion_menu_int = int(opcion_menu)
            while opcion_menu_int > 5 or opcion_menu_int < 1:
                print("ERROR: Solo se aceptan numeros del 1-5, vuelve a intentarlo: ")
                opcion_menu = input("Ingrese una opcion: ")
                opcion_menu_int = int(opcion_menu)
            else:
                if opcion_menu_int == 5:
                    print("Cerrar sistema")
                    print("Cerrando el programa...")
                    print("El sistema finalizo con exito")
                    break
                elif opcion_menu_int == 4:
                    print("Ver resumen general")
                    ocupados_dia_lunes = 0
                    if lunes1 != "":
                        ocupados_dia_lunes += 1
                    if lunes2 != "":
                        ocupados_dia_lunes += 1
                    if lunes3 != "":
                        ocupados_dia_lunes += 1
                    if lunes4 != "":
                        ocupados_dia_lunes += 1
                    libres_dia_lunes = 4 - ocupados_dia_lunes
                    ocupados_dia_martes = 0
                    if martes1 != "":
                        ocupados_dia_martes += 1
                    if martes2 != "":
                        ocupados_dia_martes += 1
                    if martes3 != "":
                        ocupados_dia_martes += 1
                    libres_dia_martes = 3 - ocupados_dia_martes
                    print(f"Lunes - turnos ocupados: {ocupados_dia_lunes}, turnos disponibles: {libres_dia_lunes}")
                    print(f"Martes - turnos ocupados: {ocupados_dia_martes}, turnos disponibles: {libres_dia_martes}")
                    if ocupados_dia_lunes > ocupados_dia_martes:
                        print("Día con más turnos ocupados: Dia Lunes")
                    elif ocupados_dia_martes > ocupados_dia_lunes:
                        print("Día con más turnos ocupados: Día Martes")
                    else:
                        print("Empate entre ambos días")
                elif opcion_menu_int == 3:
                    print("Ver agenda del día")
                    print("1. Lunes")
                    print("2. Martes")
                    opcion_dia = input("Elija el dia: ")
                    while not opcion_dia.isdigit():
                        print("ERROR: Ingreso un dato no valido, vuelve a intentarlo.")
                        opcion_dia = input("Elija el dia: ")
                    else:
                        opcion_dia_int = int(opcion_dia)
                        while opcion_dia_int < 1 or opcion_dia_int > 2:
                            print("ERROR: Solo se aceptan 1 o 2, vuelve a intentarlo: ")
                            opcion_dia = input("Elija el dia: ")
                            opcion_dia_int = int(opcion_dia)
                        else:
                            if opcion_dia_int == 1:
                                print("Turnos Lunes")
                                print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
                                print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
                                print("Turno 3:", lunes3 if lunes3 != "" else "(libre)")
                                print("Turno 4:", lunes4 if lunes4 != "" else "(libre)")
                            else:
                                print("Turnos Martes")
                                print("Turno 1:", martes1 if martes1 != "" else "(libre)")
                                print("Turno 2:", martes2 if martes2 != "" else "(libre)")
                                print("Turno 3:", martes3 if martes3 != "" else "(libre)")
                elif opcion_menu_int == 2:
                    print("Cancelar turno")
                    print("1. Lunes")
                    print("2.Martes")
                    opcion_dia = input("Elija el dia: ")
                    while not opcion_dia.isdigit():
                        print("ERROR: Ingreso un dato no valido, vuelve a intentarlo.")
                        opcion_dia = input("Elija el dia: ")
                    else:
                        opcion_dia_int = int(opcion_dia)
                        while opcion_dia_int < 1 or opcion_dia_int > 2:
                            print("ERROR: Solo se aceptan 1 o 2, vuelve a intentarlo: ")
                            opcion_dia = input("Elija el dia: ")
                            opcion_dia_int = int(opcion_dia)
                        else:
                            if opcion_dia_int == 1:
                                nombre_paciente = input("Ingresa el nombre del paciente: ")
                                while not nombre_paciente.isalpha():
                                    print("ERROR: Ingreso un dato no valido, vuelve a intentarlo.")
                                    nombre_paciente = input("Ingresa el nombre del paciente: ")
                                else:
                                    if nombre_paciente == lunes1:
                                        lunes1 = ""
                                        print("Turno cancelado")
                                    elif nombre_paciente == lunes2:
                                        lunes2 = ""
                                        print("Turno cancelado")
                                    elif nombre_paciente == lunes3:
                                        lunes3 = ""
                                        print("Turno cancelado")
                                    elif nombre_paciente == lunes4:
                                        lunes4 = ""
                                        print("Turno cancelado")
                                    else:
                                        print("Error: el paciente no existe")
                            else:
                                nombre_paciente = input("Ingresa el nombre del paciente: ")
                                while not nombre_paciente.isalpha():
                                    print("ERROR: Ingreso un dato no valido, vuelve a intentarlo.")
                                    nombre_paciente = input("Ingresa el nombre del paciente: ")
                                else:
                                    if nombre_paciente == martes1:
                                        martes1 = ""
                                        print("Turno cancelado")
                                    elif nombre_paciente == martes2:
                                        martes2 = ""
                                        print("Turno cancelado")
                                    elif nombre_paciente == martes3:
                                        martes3 = ""
                                        print("Turno cancelado")
                                    else:
                                        print("Error: el paciente no existe")
                elif opcion_menu_int == 1:
                    print("Reservar turno")
                    print("1. Lunes")
                    print("2. Martes")
                    opcion_dia = input("Elija el dia: ")
                    while not opcion_dia.isdigit():
                        print("ERROR: Ingreso un dato no valido, vuelve a intentarlo.")
                        opcion_dia = input("Elija el dia: ")
                    else:
                        opcion_dia_int = int(opcion_dia)
                        while opcion_dia_int < 1 or opcion_dia_int > 2:
                            print("ERROR: Solo se aceptan 1 o 2, vuelve a intentarlo: ")
                            opcion_dia = input("Elija el dia: ")
                            opcion_dia_int = int(opcion_dia)
                        else:
                            if opcion_dia_int == 1:
                                nombre_paciente = input("Ingresa el nombre del paciente: ")
                                while not nombre_paciente.isalpha():
                                    print("ERROR: Ingreso un dato no valido, vuelve a intentarlo.")
                                    nombre_paciente = input("Ingresa el nombre del paciente: ")
                                else:
                                    if nombre_paciente == lunes1 or nombre_paciente == lunes2 or nombre_paciente == lunes3 or nombre_paciente == lunes4:
                                        print("Error: el paciente ya tiene turno ese día")
                                    else:
                                        if lunes1 == "":
                                            lunes1 = nombre_paciente
                                            print("Turno reservado en el espacio 1")
                                        elif lunes2 == "":
                                            lunes2 = nombre_paciente
                                            print("Turno reservado en el espacio 2")
                                        elif lunes3 == "":
                                            lunes3 = nombre_paciente
                                            print("Turno reservado en el espacio 3")
                                        elif lunes4 == "":
                                            lunes4 = nombre_paciente
                                            print("Turno reservado en el espacio 4")
                                        else:
                                            print("No hay turnos disponibles ese día")
                            else:
                                nombre_paciente = input("Ingresa el nombre del paciente: ")
                                while not nombre_paciente.isalpha():
                                    print("ERROR: Ingreso un dato no valido, vuelve a intentarlo.")
                                    nombre_paciente = input("Ingresa el nombre del paciente: ")
                                else:
                                    if nombre_paciente == martes1 or nombre_paciente == martes2 or nombre_paciente == martes3:
                                        print("Error: el paciente ya tiene turno ese día")
                                    else:
                                        if martes1 == "":
                                            martes1 = nombre_paciente
                                            print("Turno reservado en el espacio 1")
                                        elif martes2 == "":
                                            martes2 = nombre_paciente
                                            print("Turno reservado en el espacio 2")
                                        elif martes3 == "":
                                            martes3 = nombre_paciente
                                            print("Turno reservado en el espacio 3")
                                        else:
                                            print("No hay turnos disponibles ese día")


#Ejercicio 4  — “Escape Room: La Bóveda”
nombre_agente = input("Ingresa tu nombre agente: ")
while not nombre_agente.isalpha():
    print("ERROR: Ingreso un dato no valido, vuelve a intentarlo.")
    nombre_agente = input("Ingresa tu nombre agente: ")
else:
    energia = 100
    tiempo = 12
    cerraduras_abiertas = 0
    alarma = False
    codigo_parcial = ""
    veces_forzando_seguidas = 0   # NUEVO: contador de la racha anti-spam

    while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
        print(f"Energia: {energia}")
        print(f"Tiempo: {tiempo}")
        print(f"Cerraduras abiertas: {cerraduras_abiertas}")
        print(f"Alarma: {alarma}")
        print(f"Codigo Parcial: {codigo_parcial}")
        print()
        print("MENU")
        print("1. Forzar cerradura")
        print("2. Hackear panel")
        print("3. Descansar")
        elegir_opcion = input("Elige una opcion: ")
        while not elegir_opcion.isdigit():
            print("ERROR: Ingreso un dato no valido, vuelve a intentarlo. ")
            elegir_opcion = input("Elige una opcion: ")
        else:
            elegir_opcion_int = int(elegir_opcion)
            while elegir_opcion_int > 3 or elegir_opcion_int < 1:
                print("ERROR: Solo se aceptan numeros del 1-3, vuelve a intentarlo: ")
                elegir_opcion = input("Ingrese una opcion: ")
                elegir_opcion_int = int(elegir_opcion)
            else:
                if elegir_opcion_int == 1:
                    print("Forzar cerradura")
                    energia -= 20
                    tiempo -= 2
                    veces_forzando_seguidas += 1   # sumo la racha

                    if veces_forzando_seguidas == 3:
                        print("¡La cerradura se trabó! Se activó la alarma.")
                        alarma = True
                    else:
                        if energia < 40:
                            print("Riesgo de alarma!")
                            numero_riesgo = input("Elija un numero 1-3: ")
                            while not numero_riesgo.isdigit():
                                print("ERROR: Ingreso un dato no valido, vuelve a intentarlo. ")
                                numero_riesgo = input("Elija un numero 1-3: ")
                            else:
                                numero_riesgo_int = int(numero_riesgo)
                                while numero_riesgo_int > 3 or numero_riesgo_int < 1:
                                    print("ERROR: Solo se aceptan numeros del 1-3, vuelve a intentarlo: ")
                                    numero_riesgo = input("Elija un numero 1-3: ")
                                    numero_riesgo_int = int(numero_riesgo)
                                else:
                                    if numero_riesgo_int == 3:
                                        alarma = True
                                    else:
                                        cerraduras_abiertas += 1
                                        print("¡Cerradura abierta con éxito!")
                        else:
                            cerraduras_abiertas += 1
                            print("¡Cerradura abierta con éxito!")

                elif elegir_opcion_int == 2:
                    print("Hackear panel")
                    veces_forzando_seguidas = 0   # se corta la racha
                    energia -= 10
                    tiempo -= 3
                    for i in range(4):
                        codigo_parcial += "A"
                        print(f"Paso: {i+1}/4 - Código parcial: {codigo_parcial}")
                    if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
                        cerraduras_abiertas += 1
                        print("¡Codigo completo! Se abrio una puerta automaticamente.")

                elif elegir_opcion_int == 3:
                    print("Descansar")
                    veces_forzando_seguidas = 0   # se corta la racha
                    energia += 15
                    if energia > 100:
                        energia = 100
                    tiempo -= 1
                    if alarma == True:
                        energia -= 10

        if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
            print("El sistema se bloqueo")
            print("Perdiste")
            break
    else:
        if cerraduras_abiertas == 3:
            print("¡VICTORIA! Abriste la boveda.")
        elif energia <= 0 or tiempo <= 0:
            print("Te quedaste sin tiempo ni energia")
            print("Perdiste")                     


#Ejercicio 5  — “Escape Room:"La Arena del Gladiador"
nombre_gladiador = input("Hola guerrero/a, ingresa tu nombre: ")
while not nombre_gladiador.isalpha() or nombre_gladiador == "":
    print("Error: Solo se permiten letras, vuelve a intentarlo.")
    nombre_gladiador = input("Hola guerrero/a, ingresa tu nombre: ")
else:
    vida_gladiador = 100
    vida_enemigo = 100
    posiones_vida = 3
    danio_base_gladiador = 15
    danio_base_enemigo = 12          
    turno_gladiador = True

    while vida_gladiador > 0 and vida_enemigo > 0:
        turno_gladiador = True       
        while turno_gladiador:
            print(f"Vida del gladiador: {vida_gladiador}")
            print(f"Vida del enemigo: {vida_enemigo}")
            print(f"Pociones de vida: {posiones_vida}")
            print()
            print("MENU")
            print("1. Ataque Pesado")
            print("2. Rafaga Veloz")
            print("3. Curar")
            opcion_menu = input("Ingresa una opcion: ")
            while not opcion_menu.isdigit():
                print("ERROR: Ingreso un dato no valido, vuelve a intentarlo. ")
                opcion_menu = input("Ingresa una opcion: ")
            else:
                opcion_menu_int = int(opcion_menu)
                while opcion_menu_int > 3 or opcion_menu_int < 1:
                    print("ERROR: Solo se aceptan numeros del 1-3, vuelve a intentarlo: ")
                    opcion_menu = input("Ingresa una opcion: ")
                    opcion_menu_int = int(opcion_menu)   
                else:
                    if opcion_menu_int == 1:              
                        if vida_enemigo < 20:
                            print("Hiciste un golpe critico")
                            danio_final = danio_base_gladiador * 1.5  
                            vida_enemigo -= danio_final
                            print(f"Atacaste al enemigo por {danio_final} puntos de danio")
                        else:
                            vida_enemigo -= danio_base_gladiador
                            print(f"Atacaste al enemigo por {danio_base_gladiador} puntos de danioo")
                        turno_gladiador = False            
                    elif opcion_menu_int == 2:
                        for golpe in range(3):
                            vida_enemigo -= 5
                            print("Golpe conectado por 5 de danio")
                        turno_gladiador = False           
                    else:  
                        if posiones_vida > 0:
                            print("Te curaste con una pocion!")
                            vida_gladiador += 30
                            posiones_vida -= 1
                        else:                                
                            print("No quedan pociones!")
                        turno_gladiador = False       
        else:
            if vida_enemigo > 0:     
                print("El enemigo te ataco por 12 puntos de danio!")
                vida_gladiador -= danio_base_enemigo

    if vida_gladiador > 0:
        print(f"VICTORIA! {nombre_gladiador} ha ganado la batalla.")
    else:
        print("DERROTA. Has caido en combate.")

