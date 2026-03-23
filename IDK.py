#Dilan Correa, Juan Pablo Martinez
from collections import deque

def bfs(grafo, inicio):
    visitados = set()
    cola = deque([inicio])
    recorrido = []
    while cola:
        nodo = cola.popleft()
        if nodo not in visitados:
            visitados.add(nodo)
            recorrido.append(nodo)
            if nodo in grafo:
                cola.extend(sorted(grafo[nodo] - visitados))
    return recorrido

def dfs(grafo, inicio, visitados=None):
    if visitados is None:
        visitados = []
    visitados.append(inicio)
    if inicio in grafo:
        for vecino in sorted(grafo[inicio]):
            if vecino not in visitados:
                dfs(grafo, vecino, visitados)
    return visitados

# --- Bloque de ejecución ---
try:
    print("--- CONFIGURACIÓN DEL GRAFO ---")
    n_conexiones = int(input("¿Cuántas conexiones tiene el grafo?: "))
    grafo = {}

    print("Ingresa las conexiones (ejemplo: A B):")
    for i in range(n_conexiones):
        datos = input(f" Conexión {i + 1}: ").upper().split()
        if len(datos) == 2:
            u, v = datos
            if u not in grafo: grafo[u] = set()
            if v not in grafo: grafo[v] = set()
            grafo[u].add(v)
            grafo[v].add(u)

    # Bucle para validar el nodo de inicio
    while True:
        nodo_inicio = input("\n¿Desde qué nodo empezar (A, B, C...)? : ").upper()
        
        if nodo_inicio in grafo:
            print("\n" + "="*30)
            print(f"RESULTADOS DESDE EL NODO {nodo_inicio}:")
            print(f"Recorrido BFS: {bfs(grafo, nodo_inicio)}")
            print(f"Recorrido DFS: {dfs(grafo, nodo_inicio)}")
            print("="*30)
            break  # Sale del bucle porque el nodo es válido
        else:
            print(f"¡Error! El nodo '{nodo_inicio}' no existe. Por favor, ingresa uno que se encuentre en las conexiones.")

except Exception as e:
    print(f"\nOcurrió un error: {e}")

input("\nPresiona ENTER para salir...")