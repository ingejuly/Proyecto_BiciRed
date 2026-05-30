# 🚲 BiciRed — Sistema Inteligente de Préstamo de Bicicletas

> Proyecto de Estructuras de Datos No Lineales — Grafos

---

## 📋 Descripción

**BiciRed** es una aplicación visual que simula un sistema de préstamo de bicicletas usando **grafos** como estructura de datos central. Permite registrar estaciones, definir rutas entre ellas y aplicar algoritmos clásicos de grafos sobre la red.

---

## 🧠 Algoritmos implementados

### 🔵 BFS (Breadth First Search — Búsqueda en Anchura)

**¿Para qué sirve?**
- Encontrar la ruta con **menor número de paradas** entre dos estaciones.
- Explorar el sistema por **niveles** de distancia desde un punto de origen.

**¿Cómo funciona?**
1. Se parte de la estación origen y se agrega a una cola.
2. Se visitan todos los vecinos del nodo actual (nivel 1).
3. Luego los vecinos de los vecinos (nivel 2), y así sucesivamente.
4. Cuando se llega al destino, se reconstruye el camino.

**Complejidad:** O(V + E) donde V = vértices, E = aristas.

**Ejemplo:**
```
Inicio: A   Destino: E
Nivel 0: A
Nivel 1: B, C, D
Nivel 2: E  ← ¡Encontrado!
Ruta: A → B → E
```

---

### 🟡 Prim (Árbol de Expansión Mínima)

**¿Para qué sirve?**
- Conectar **todas** las estaciones usando el **menor costo total** posible.
- Simula la construcción económica de ciclovías entre estaciones.

**¿Cómo funciona?**
1. Se comienza desde cualquier estación.
2. En cada paso se escoge la arista de **menor peso** que conecte un nodo nuevo.
3. Se repite hasta conectar todas las estaciones.

**Complejidad:** O(E log V) con cola de prioridad (heap).

**Ejemplo con el grafo demo:**
```
Paso 1: A→D  costo 1  (más barata disponible)
Paso 2: A→B  costo 2
Paso 3: D→C  costo 2
Paso 4: B→E  costo 3
─────────────────────
Total MST:   8
```

---

## 🖥️ Interfaz Gráfica

La aplicación usa **Tkinter** (incluido en Python) y ofrece:

| Función | Descripción |
|---|---|
| Canvas interactivo | Visualización del grafo con nodos y aristas |
| Arrastrar nodos | Reorganiza el grafo libremente |
| Clic derecho | Ver información detallada de un nodo |
| Animación BFS | Muestra la exploración nodo por nodo |
| Animación Prim | Muestra la construcción del MST paso a paso |
| Log de resultados | Registro detallado de cada ejecución |

**Colores:**
- 🔵 Azul → nodos normales
- 🟢 Verde → ruta BFS encontrada / nodos visitados
- 🟡 Dorado → aristas del MST (Prim)
- 🔴 Rosa → nodo inicio/fin de una ruta

---

## 🚀 Instalación y ejecución

### Requisitos
- Python 3.8 o superior
- Tkinter (incluido en Python estándar)

### En Windows
```bash
# Simplemente ejecutar:
python main.py
```

### En Linux/Ubuntu
```bash
# Si Tkinter no está instalado:
sudo apt install python3-tk

# Ejecutar:
python3 main.py
```

### En macOS
```bash
python3 main.py
```

---

## 📁 Estructura del proyecto

```
ProyectoGrafos/
│
├── main.py       # Punto de entrada — ejecuta la aplicación
├── interfaz.py   # Interfaz gráfica con Tkinter
├── grafo.py      # Estructura de datos Grafo (lista de adyacencia)
├── bfs.py        # Algoritmo BFS + exploración por niveles
├── prim.py       # Algoritmo de Prim (MST)
└── README.md     # Este archivo
```

---

## 📊 Grafo de ejemplo incluido

```
      (2)
  A -------- B
  |  \       |  \
(4)|  (1)\   |(3)  \(3)
  |       \  |       \
  C ------- D ------- E
       (2)       (5)
```

**Estaciones:** A, B, C, D, E  
**Rutas:** A-B(2), A-C(4), A-D(1), B-D(3), B-E(3), C-D(2), D-E(5)

---

## 📚 Conceptos clave de Grafos

| Concepto | Definición |
|---|---|
| **Nodo / Vértice** | Estación de bicicletas |
| **Arista** | Ruta entre dos estaciones |
| **Peso** | Distancia o costo de la ruta |
| **Grafo no dirigido** | Las rutas son de doble vía |
| **Grafo ponderado** | Las aristas tienen peso/costo |
| **MST** | Árbol que conecta todos los nodos con costo mínimo |
| **BFS** | Algoritmo que explora nivel por nivel |

---

## 👩‍💻 Tecnologías

- **Python 3** — Lenguaje principal
- **Tkinter** — Interfaz gráfica nativa
- **collections.deque** — Cola eficiente para BFS
- **heapq** — Cola de prioridad (min-heap) para Prim

---

*Proyecto académico — Estructuras de Datos No Lineales*