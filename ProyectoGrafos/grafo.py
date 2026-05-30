from collections import defaultdict

class Grafo:
    def __init__(self):
        self.adyacencia = defaultdict(list)
        self.estaciones = {}
        self.aristas = []

    def agregar_estacion(self, nombre, x=0, y=0, descripcion=""):
        if nombre not in self.estaciones:
            self.estaciones[nombre] = {"nombre": nombre, "x": x, "y": y, "descripcion": descripcion}
            return True
        return False

    def agregar_ruta(self, origen, destino, peso):
        if origen not in self.estaciones or destino not in self.estaciones:
            return False
        for vecino, _ in self.adyacencia[origen]:
            if vecino == destino:
                return False
        self.adyacencia[origen].append((destino, peso))
        self.adyacencia[destino].append((origen, peso))
        self.aristas.append((peso, origen, destino))
        return True

    def eliminar_estacion(self, nombre):
        if nombre not in self.estaciones:
            return False
        del self.estaciones[nombre]
        if nombre in self.adyacencia:
            del self.adyacencia[nombre]
        for nodo in self.adyacencia:
            self.adyacencia[nodo] = [(v, p) for v, p in self.adyacencia[nodo] if v != nombre]
        self.aristas = [(p, u, v) for p, u, v in self.aristas if u != nombre and v != nombre]
        return True

    def eliminar_ruta(self, origen, destino):
        self.adyacencia[origen] = [(v, p) for v, p in self.adyacencia[origen] if v != destino]
        self.adyacencia[destino] = [(v, p) for v, p in self.adyacencia[destino] if v != origen]
        self.aristas = [(p, u, v) for p, u, v in self.aristas
                        if not ((u == origen and v == destino) or (u == destino and v == origen))]

    def obtener_vecinos(self, nodo):
        return self.adyacencia.get(nodo, [])

    def obtener_estaciones(self):
        return list(self.estaciones.keys())

    def obtener_aristas(self):
        return self.aristas

    def esta_conectado(self):
        if not self.estaciones:
            return True
        visitados = set()
        inicio = next(iter(self.estaciones))
        cola = [inicio]
        visitados.add(inicio)
        while cola:
            actual = cola.pop(0)
            for vecino, _ in self.adyacencia[actual]:
                if vecino not in visitados:
                    visitados.add(vecino)
                    cola.append(vecino)
        return len(visitados) == len(self.estaciones)

    def cargar_ejemplo(self):
        self.estaciones = {}
        self.adyacencia = defaultdict(list)
        self.aristas = []
        estaciones = [
            ("A", 150, 120, "Estación Central"),
            ("B", 400, 120, "Estación Norte"),
            ("C", 150, 340, "Estación Sur"),
            ("D", 400, 340, "Estación Este"),
            ("E", 620, 340, "Estación Terminal"),
        ]
        for nombre, x, y, desc in estaciones:
            self.agregar_estacion(nombre, x, y, desc)
        rutas = [
            ("A", "B", 2), ("A", "C", 4), ("A", "D", 1),
            ("B", "D", 3), ("B", "E", 3), ("C", "D", 2), ("D", "E", 5),
        ]
        for o, d, p in rutas:
            self.agregar_ruta(o, d, p)