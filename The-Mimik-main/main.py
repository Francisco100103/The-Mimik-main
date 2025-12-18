from negocio import registrar_usuario, iniciar_sesion
from interfaces_usuario import menu_inicial
from servicios.api_service import get_usuarios, post_usuario, delete_usuario
from servicios.serper import busqueda


def app():
    while True:
        menu_inicial()
        opcion_inicial = input('Seleccione su opción [0-5]: ')

        # ---------- POST ----------
        if opcion_inicial == '1':
            nombre = input("Nombre: ")
            email = input("Email: ")

            nuevo_usuario = {
                "name": nombre,
                "email": email
            }

            respuesta = post_usuario(nuevo_usuario)
            if respuesta:
                print("Usuario creado:", respuesta)

        # ---------- LOGIN ----------
        elif opcion_inicial == '2':
            if iniciar_sesion():
                print("Iniciando Sistema...")

        # ---------- BUSQUEDA ----------
        elif opcion_inicial == '3':
            busqueda()

        # ---------- GET ----------
        elif opcion_inicial == '4':
            usuarios = get_usuarios()
            if usuarios:
                for u in usuarios:
                    print(f"{u['id']} - {u['name']}")

        # ---------- DELETE ----------
        elif opcion_inicial == '5':
            user_id = input("Ingrese ID del usuario a eliminar: ")

            if delete_usuario(user_id):
                print("Usuario eliminado correctamente")
            else:
                print("No se pudo eliminar el usuario")

        # ---------- SALIR ----------
        elif opcion_inicial == '0':
            print('Saliendo...')
            break

        else:
            print('Opcion Incorrecta, vuelva a intentar...')


app()


