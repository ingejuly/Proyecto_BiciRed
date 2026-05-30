from collections import deque

def bfs(grafo, inicio, destino):
    if inicio not in grafo.estaciones or destino not in grafo.estaciones:
        return {"ruta": [], "visitados": [], "encontrado": False, "pasos": 0, "costo": 0}
    if inicio == destino:
        return {"ruta": [inicio], "visitados": [inicio], "encontrado": True, "pasos": 0, "costo": 0}

    cola = deque()
    cola.append((inicio, [inicio]))
    visitados = []
    nodos_vistos = set()
    nodos_vistos.add(inicio)

    while cola:
        actual, camino = cola.popleft()
        visitados.append(actual)
        for vecino, peso in grafo.obtener_vecinos(actual):
            if vecino not in nodos_vistos:
                nuevo_camino = camino + [vecino]
                nodos_vistos.add(vecino)
                if vecino == destino:
                    visitados.append(vecino)
                    costo = _calcular_costo(grafo, nuevo_camino)
                    return {"ruta": nuevo_camino, "visitados": visitados,
                            "encontrado": True, "pasos": len(nuevo_camino) - 1, "costo": costo}
                cola.append((vecino, nuevo_camino))

    return {"ruta": [], "visitados": visitados, "encontrado": False, "pasos": 0, "costo": 0}

def bfs_nivel(grafo, inicio):
    if inicio not in grafo.estaciones:
        return {"niveles": {}, "visitados": []}
    niveles = {}
    visitados = []
    nodos_vistos = set()
    nodos_vistos.add(inicio)
    cola = deque()
    cola.append((inicio, 0))
    niveles[0] = [inicio]
    while cola:
        actual, nivel = cola.popleft()
        visitados.append(actual)
        siguiente_nivel = nivel + 1
        for vecino, _ in grafo.obtener_vecinos(actual):
            if vecino not in nodos_vistos:
                nodos_vistos.add(vecino)
                if siguiente_nivel not in niveles:
                    niveles[siguiente_nivel] = []
                niveles[siguiente_nivel].append(vecino)
                cola.append((vecino, siguiente_nivel))
    return {"niveles": niveles, "visitados": visitados}

def _calcular_costo(grafo, ruta):
    costo = 0
    for i in range(len(ruta) - 1):
        for vecino, peso in grafo.obtener_vecinos(ruta[i]):
            if vecino == ruta[i + 1]:
                costo += peso
                break
    return costo