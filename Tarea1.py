from graphviz import Digraph
import os


class Nodo:
    def __init__(self, nombre, apellido, carnet):
        self.nombre = nombre
        self.apellido = apellido
        self.carnet = carnet
        self.siguiente = None
        self.anterior = None


class ListaDoble:
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.contador = 0  

  
    def insertar_al_principio(self, nodo):
        if self.cabeza is None:
            self.cabeza = self.cola = nodo
        else:
            nodo.siguiente = self.cabeza
            self.cabeza.anterior = nodo
            self.cabeza = nodo

        self.contador += 1
        print(f"\nNodo {nodo.carnet} insertado al principio.")
        self.visualizar()


    def insertar_al_final(self, nodo):
        if self.cola is None:
            self.cabeza = self.cola = nodo
        else:
            self.cola.siguiente = nodo
            nodo.anterior = self.cola
            self.cola = nodo

        self.contador += 1
        print(f"\nNodo {nodo.carnet} insertado al final.")
        self.visualizar()


    def eliminar_por_valor(self, carnet):
        actual = self.cabeza

        while actual:
            if actual.carnet == carnet:

                if actual.anterior:
                    actual.anterior.siguiente = actual.siguiente
                else:
                    self.cabeza = actual.siguiente

                if actual.siguiente:
                    actual.siguiente.anterior = actual.anterior
                else:
                    self.cola = actual.anterior

                self.contador += 1
                print(f"\nNodo {carnet} eliminado.")
                self.visualizar()
                return

            actual = actual.siguiente

        print(f"\nNo se encontró nodo con carnet {carnet}.")

 
    def mostrar_lista(self):
        actual = self.cabeza
        cadena = "None "

        while actual:
            cadena += f"<- [{actual.carnet} {actual.nombre} {actual.apellido}] -> "
            actual = actual.siguiente

        cadena += "None"
        print("\nLista actual:")
        print(cadena)

    
    def visualizar(self):
        try:
            
            carpeta = "graficos"
            os.makedirs(carpeta, exist_ok=True)

            if self.cabeza is None:
                print("La lista está vacía. No se genera gráfico.")
                return

            dot = Digraph(comment="Lista Doblemente Enlazada")
            dot.attr(rankdir='LR')  
            actual = self.cabeza

            while actual:
                etiqueta = f"{actual.carnet}\n{actual.nombre} {actual.apellido}"
                dot.node(str(actual.carnet), etiqueta, shape="box")

                if actual.siguiente:
                    dot.edge(str(actual.carnet),
                             str(actual.siguiente.carnet),
                             dir="both")

                actual = actual.siguiente

            nombre_archivo = f"lista_doble_{self.contador}"
            ruta = os.path.join(carpeta, nombre_archivo)

            dot.render(ruta, format="png", cleanup=True)

            print("Gráfico generado en:")
            print(os.path.abspath(ruta + ".png"))

        except Exception as e:
            print("ERROR al generar Graphviz:")
            print(e)


def menu():
    lista = ListaDoble()

    while True:
        print("\n==============================")
        print("  MENÚ LISTA DOBLEMENTE ENLAZADA")
        print("==============================")
        print("1. Insertar al principio")
        print("2. Insertar al final")
        print("3. Eliminar por carnet")
        print("4. Mostrar lista")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            apellido = input("Apellido: ")
            carnet = input("Carnet: ")

            nodo = Nodo(nombre, apellido, carnet)
            lista.insertar_al_principio(nodo)

        elif opcion == "2":
            nombre = input("Nombre: ")
            apellido = input("Apellido: ")
            carnet = input("Carnet: ")

            nodo = Nodo(nombre, apellido, carnet)
            lista.insertar_al_final(nodo)

        elif opcion == "3":
            carnet = input("Ingrese el carnet a eliminar: ")
            lista.eliminar_por_valor(carnet)

        elif opcion == "4":
            lista.mostrar_lista()

        elif opcion == "5":
            print("\nSaliendo del programa...")
            break

        else:
            print("Opción inválida. Intente nuevamente.")

if __name__ == "__main__":
    menu()
