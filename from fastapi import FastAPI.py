# =============================
# MINI SISTEMA DE CONTACTOS
# =============================

# CLASE CONTACTO
class Contacto:
    contador = 1

    def __init__(self, nombre, direccion, telefono):
        self.id = Contacto.contador
        Contacto.contador += 1

        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono


# =============================
# LISTA DE CONTACTOS
# =============================

contactos = []

# =============================
# MENÚ
# =============================

while True:

    print("\n====== AGENDA DE CONTACTOS ======")
    print("1. Registrar contacto")
    print("2. Ver contactos")
    print("3. Buscar contacto por ID")
    print("4. Salir")

    opcion = input("Seleccione opción: ")

    # =========================
    # REGISTRAR CONTACTO
    # =========================
    if opcion == "1":

        nombre = input("Nombre: ")
        direccion = input("Dirección: ")
        telefono = input("Teléfono: ")

        contacto = Contacto(nombre, direccion, telefono)

        contactos.append(contacto)

        print("Contacto registrado.")
        print("ID asignado:", contacto.id)

    # =========================
    # VER CONTACTOS
    # =========================
    elif opcion == "2":

        if len(contactos) == 0:
            print("No hay contactos registrados.")
        else:

            for contacto in contactos:

                print("\nID:", contacto.id)
                print("Nombre:", contacto.nombre)
                print("Dirección:", contacto.direccion)
                print("Teléfono:", contacto.telefono)

    # =========================
    # BUSCAR CONTACTO POR ID
    # =========================
    elif opcion == "3":

        id_buscar = int(input("Ingrese ID: "))

        encontrado = False

        for contacto in contactos:

            if contacto.id == id_buscar:

                print("\nContacto encontrado")
                print("Nombre:", contacto.nombre)
                print("Dirección:", contacto.direccion)
                print("Teléfono:", contacto.telefono)

                encontrado = True

        if encontrado == False:
            print("Contacto no encontrado.")

    # =========================
    # SALIR
    # =========================
    elif opcion == "4":

        print("Saliendo...")
        break

    else:
        print("Opción inválida.")