import heapq

def prim(grafo, inicio=None):
    estaciones = grafo.obtener_estaciones()
    if not estaciones:
        return {"aristas_mst": [], "costo_total": 0, "pasos": [], "completado": False}
    if inicio is None or inicio not in grafo.estaciones:
        inicio = estaciones[0]

    visitados = set()
    visitados.add(inicio)
    heap = []
    for vecino, peso in grafo.obtener_vecinos(inicio):
        heapq.heappush(heap, (peso, inicio, vecino))

    aristas_mst = []
    costo_total = 0
    pasos = []
    pasos.append(f"▶ Inicio desde estación '{inicio}'")

    while heap and len(visitados) < len(estaciones):
        peso, u, v = heapq.heappop(heap)
        if v in visitados:
            pasos.append(f"  ✗ Arista {u}-{v} (costo {peso}) → ya visitado, se omite")
            continue
        visitados.add(v)
        aristas_mst.append((peso, u, v))
        costo_total += peso
        pasos.append(f"  ✔ Arista {u}→{v} (costo {peso}) — Costo acumulado: {costo_total}")
        for vecino, p in grafo.obtener_vecinos(v):
            if vecino not in visitados:
                heapq.heappush(heap, (p, v, vecino))

    completado = len(visitados) == len(estaciones)
    pasos.append(f"\n✅ MST completado — Costo mínimo total: {costo_total}" if completado
                 else f"\n⚠ Grafo desconectado")
    return {"aristas_mst": aristas_mst, "costo_total": costo_total,
            "pasos": pasos, "completado": completado}