import json
import os 

DB_REGISTRO= "datos.json"

def borrar_pantalla():
    # Esto borra la pantalla independientemente del OS.
    print("\033[2J\033[H", end="")
    # Funciona casi como import OS. Es posible cambiarlo al OS al ser modular

def pedir_opcion():
    return input()

def pausa():
    print("Presiona enter para continuar . . .")
    input()

def existen_registros():
    existen = False
    if len(gestor.registros)>0:
        existen = True
    return existen

def validar_int(opcion): # Regresa True si es int, False si no
    try:
        int(opcion)
        resultado=True
    except ValueError:
        resultado=False
    return resultado

def id_registro_valido(indice_id): # Busca si existe el ID
    encontrado = False
    for item in gestor.registros:
        if item.id == indice_id:
            encontrado = True
    return encontrado

def recorrer_id(indice_id_borrado): # Al borrar, los pone en órden ascendente
    for item in gestor.registros:
        if item.id>indice_id_borrado:
            item.id=item.id-1
    # Aunque en la prácrica el ID debe ser único e inmutable, en este caso el id
    # funcionaría más como el número del registro para poderlo ubicar, se puede 
    # omitir la fucnion, para que cada ID sea, ahora sí, único e inmutable.

def mostrar_registro_singular(indice_id):
    print(f"ID: {indice_id.id}")
    print(f"Nombre: {indice_id.nombre}")
    print(f"Completado: {indice_id.completado} \n")

def mostrar_registros():
    if not existen_registros():
        print("No hay registros por mostrar \n")
    else:       
        for item in gestor.registros:
            mostrar_registro_singular(item)

def crear_registro():
    print("Escribe el nombre del registro ")
    nombre_registro = pedir_opcion()

    id_registro = len(gestor.registros) + 1
    
    nuevo_registro = Registro(id_registro, nombre_registro)

    gestor.registros.append(nuevo_registro)
    print("\nRegistro creado con éxito.")
    pausa()

def borrar_registro():
    if not existen_registros():
        print("No hay registros por borrar")
        pausa()
        return

    print("Ingresa el ID del registro a borrar\n")
    mostrar_registros()
    
    while True:
        existe=False
        
        registro_borrable = pedir_opcion()
        numero=validar_int(registro_borrable)

        if numero:
            existe=id_registro_valido(int(registro_borrable))
        
        if existe: 
            gestor.registros.pop(int(registro_borrable)-1)
            recorrer_id(int(registro_borrable)-1)
            print("\nRegistro borrado con éxito")
            pausa()
            break
        elif numero: # Si sí es un número pero no existe el ID
            print("Ingresa un ID válido. Este registro no existe.")
        else:
            print("Ingresa un número")

def modificar_registro():
    if not existen_registros():
        print("No hay registros por modificar")
        pausa()
        return

    print("Elige el ID del registro a modificar \n")

    mostrar_registros()

    while True: # while True número 1
        existe=False

        opcion = pedir_opcion()
        numero = validar_int(opcion)

        if numero:
            existe = id_registro_valido(int(opcion))
        
        if existe: # if número 1
            datos_registro_modificable = gestor.registros[int(opcion)-1]
            borrar_pantalla()

            print(f"-- Modificar Regsitro {opcion}-- \n")
            mostrar_registro_singular(datos_registro_modificable)

            print("Elige qué quieres modificar: \n")
            print("1) Nombre")
            print("2) Completado \n")

            while True: # while True número 2
                modificar=pedir_opcion()
                es_numero=validar_int(modificar)

                if es_numero:
                    modificar=int(modificar) # Para poder comparar como int
                
                if es_numero and ((modificar == 1) or (modificar == 2)): # if número 2
                    match modificar:
                        case 1:
                            borrar_pantalla()
                            print(f"Elige el nuevo nombre del registro (actual: {datos_registro_modificable.nombre}) \n")
                            nuevo_nombre = pedir_opcion()
                            datos_registro_modificable.nombre = nuevo_nombre 
                            gestor.registros[int(opcion)-1]=datos_registro_modificable

                            print("\nRegistro modificado con éxito")
                            pausa()
                        case 2:
                            borrar_pantalla()
                            print("¿El registro está terminado? \n")
                            print("1) Sí")
                            print("2) No")

                            while True:
                                registro_terminado = pedir_opcion()
                                registro_es_numero = validar_int(registro_terminado)

                                if registro_es_numero:
                                    registro_terminado=int(registro_terminado)
                                
                                if registro_es_numero and ((registro_terminado == 1) or (registro_terminado == 2)):
                                    match registro_terminado:
                                        case 1:
                                            datos_registro_modificable.completado = True
                                        case 2:
                                            datos_registro_modificable.completado = False
                                        # Sin case _

                                    gestor.registros[int(opcion)-1]=datos_registro_modificable
                                    # Aunque se trabaje con el objeto original,
                                    # esta es la base para poder agregar la opción
                                    # de cancelar edición.
                                     
                                    print("\nRegistro modificado con éxito")
                                    pausa()

                                    break
                                else:
                                    print("Por favor ingresa una opción válida")
                        # No hay case _ porque no entra al if

                    break # Del if número 2 para salir del while True número 2
                else:
                    print("Por favor ingresa una opción válida")
            break # Del if número 1 para salir del while True número 1
                
        else:
            print("Ingresa un ID válido")

class Registro:
    def __init__(self, id, nombre, completado = False):
        self.nombre=nombre
        self.id=id
        self.completado=completado
    
    def detalles_registro(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "completado": self.completado
        }


class GestorRegistros:
    def __init__(self, ruta):
        self.ruta = ruta
        self.registros = []

    def guardar_json(self):
        lista_objetos_registros = [item.detalles_registro() for item in self.registros]

        with open(self.ruta, "w") as archivo:
            json.dump(lista_objetos_registros, archivo, indent=4)

        print(f"\nArchivo guardado en: {os.path.abspath(self.ruta)}")

    def abrir_json(self):
        try:
            with open(self.ruta, "r") as archivo:
                datos = json.load(archivo)
                return [Registro(item["id"], item["nombre"], item["completado"]) for item in datos]
        except FileNotFoundError:
            return []

gestor = GestorRegistros(DB_REGISTRO)
gestor.registros=gestor.abrir_json()


def main():
    while True:
        borrar_pantalla()

        print("Ingresa el número de la opción que desees:\n")
        print("1) Crear registro")
        print("2) Mostrar registros")
        print("3) Borrar registros")
        print("4) Modificar registro")
        print("\n0) Salir\n")
        
        while True:
            opcion=pedir_opcion()
            valido=validar_int(opcion)

            if valido:
                break
            else:
                print("Por favor ingresa un número")

        match int(opcion):
            case 0:
                gestor.guardar_json()
                break
            case 1:
                borrar_pantalla()
                print("-- Crear Registro --\n")
                crear_registro()
            case 2:
                borrar_pantalla()
                print("-- Mostrar Registros --\n")
                mostrar_registros()
                pausa()
            case 3:
                borrar_pantalla()
                print("-- Borrar Registro --\n")
                borrar_registro()
            case 4:
                borrar_pantalla()
                print("-- Modificar Registros --\n")
                modificar_registro()
            case _:
                print("Ingresa un número válido")
        

if __name__ == "__main__":
    main()