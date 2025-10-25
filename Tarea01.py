def dfa_minimization():
    """
    Implementa el algoritmo de minimización de DFA basado en Kozen Lecture 14.
    
    El algoritmo funciona de la siguiente manera:
    1. Crea una tabla de todos los pares de estados {p,q}, inicialmente sin marcar
    2. Marca {p,q} si p ∈ F y q ∉ F o viceversa (uno es final, otro no)
    3. Repite hasta que no haya cambios: si existe un par sin marcar {p,q} tal que 
       {δ(p,a), δ(q,a)} está marcado para algún símbolo a ∈ Σ, entonces marca {p,q}
    4. Cuando termina, p ≈ q si y solo si {p,q} no está marcado
    """
    
    # Leer número de casos
    c = int(input())
    
    for _ in range(c):
        # Leer número de estados
        n = int(input())
        
        # Leer alfabeto
        alphabet = input().split()
        
        # Leer estados finales
        final_states_input = input().split()
        final_states = set(map(int, final_states_input))
        
        # Leer tabla de transiciones
        # delta[estado][índice_símbolo] = estado_destino
        delta = []
        for i in range(n):
            transitions = list(map(int, input().split()))
            delta.append(transitions)
        
        # Crear tabla de pares: marked[i][j] indica si el par {i,j} está marcado
        # Solo usamos la parte triangular inferior de la matriz: i > j
        marked = [[False] * n for _ in range(n)]
        
        # PASO 2: Marcar pares donde uno es final y otro no
        for p in range(n):
            for q in range(p):
                if (p in final_states) != (q in final_states):
                    marked[p][q] = True
        
        # PASO 3: Repetir hasta que no haya cambios
        changed = True
        while changed:
            changed = False
            # Iterar sobre todos los pares no marcados
            for p in range(n):
                for q in range(p):
                    if not marked[p][q]:
                        # Verificar si existe algún símbolo a tal que {δ(p,a), δ(q,a)} está marcado
                        for symbol_idx in range(len(alphabet)):
                            next_p = delta[p][symbol_idx]
                            next_q = delta[q][symbol_idx]
                            
                            # Verificar si el par {next_p, next_q} está marcado
                            if next_p != next_q:
                                # Normalizar el par para acceder a la tabla triangular
                                i, j = max(next_p, next_q), min(next_p, next_q)
                                if marked[i][j]:
                                    marked[p][q] = True
                                    changed = True
                                    break
        
        # PASO 4: Recolectar pares equivalentes (no marcados)
        equivalent_pairs = []
        for p in range(n):
            for q in range(p):
                if not marked[p][q]:
                    # Guardar como (menor, mayor) para orden lexicográfico
                    equivalent_pairs.append((q, p))
        
        # Ordenar lexicográficamente
        equivalent_pairs.sort()
        
        # Imprimir resultado en el formato solicitado
        if equivalent_pairs:
            result = ' '.join([f"({pair[0]},{pair[1]})" for pair in equivalent_pairs])
            print(result)
        else:
            print()

if __name__ == "__main__":
    dfa_minimization()
