def eliminate_immediate_left_recursion(nonterminal, productions, used_nonterminals):
    """
    Elimina la recursión izquierda inmediata de un no terminal.
    Implementa la parte del algoritmo 4.19 que elimina A -> Aα.
    """
    alpha = []  # Producciones de la forma A -> Aα
    beta = []   # Producciones de la forma A -> β (no recursivas)
    
    # Separar las producciones
    for prod in productions:
        if prod and prod[0] == nonterminal:
            # Recursión izquierda inmediata: A -> Aα
            alpha.append(prod[1:])  # Guardar α (el resto después de A)
        else:
            # No recursivo: A -> β
            beta.append(prod)
    
    # Si no hay recursión izquierda, retornar las producciones originales
    if not alpha:
        return {nonterminal: productions}
    
    # Si beta está vacío, agregar epsilon
    if not beta:
        beta = ['e']
    
    # Crear nuevo no terminal
    new_nonterminal = get_new_nonterminal(used_nonterminals)
    used_nonterminals.add(new_nonterminal)
    
    new_productions = {}
    
    # A -> β Z para cada β
    new_productions[nonterminal] = []
    for b in beta:
        if b == 'e':
            new_productions[nonterminal].append(new_nonterminal)
        else:
            new_productions[nonterminal].append(b + new_nonterminal)
    
    # Z -> α Z | e para cada α
    new_productions[new_nonterminal] = []
    for a in alpha:
        if a == '':
            # Si α es vacío (producción era A -> A), agregar Z -> Z
            new_productions[new_nonterminal].append(new_nonterminal)
        else:
            new_productions[new_nonterminal].append(a + new_nonterminal)
    new_productions[new_nonterminal].append('e')
    
    return new_productions

def get_new_nonterminal(used_nonterminals):
    """
    Genera un nuevo no terminal comenzando desde Z hacia atrás.
    """
    for letter in 'ZYXWVUTRQPONMLKJIHGFEDCBA':
        if letter not in used_nonterminals:
            return letter
    raise ValueError("No hay suficientes letras disponibles para nuevos no terminales")

def eliminate_left_recursion(grammar):
    """
    Elimina toda la recursión izquierda usando el Algoritmo 4.19 de Aho et al.
    """
    # CAMBIO CLAVE: Mantener el orden de entrada (usar lista en lugar de sorted)
    # Python 3.7+ mantiene el orden de inserción en diccionarios
    nonterminals = list(grammar.keys())
    n = len(nonterminals)
    
    # Conjunto para rastrear no terminales utilizados
    used_nonterminals = set(nonterminals)
    
    # Crear una copia para trabajar
    working_grammar = {nt: list(prods) for nt, prods in grammar.items()}
    
    # Algoritmo 4.19: Para cada i de 1 a n
    for i in range(n):
        A_i = nonterminals[i]
        
        # Paso 2: Para cada j de 1 a i-1
        # Sustituir producciones A_i -> A_j γ donde j < i
        new_productions = []
        
        for production in working_grammar[A_i]:
            substituted = False
            
            # Verificar si la producción comienza con algún A_j donde j < i
            for j in range(i):
                A_j = nonterminals[j]
                
                # Comprobar si la producción comienza con A_j
                if production.startswith(A_j):
                    # Verificar que sea exactamente A_j (no parte de un no terminal más largo)
                    # Un no terminal es una sola letra mayúscula
                    is_exact_match = (
                        len(production) == len(A_j) or  # A_j es toda la producción
                        not production[len(A_j)].isupper()  # El siguiente carácter no es mayúscula
                    )
                    
                    if is_exact_match:
                        # Sustituir: A_i -> A_j γ por A_i -> δ γ para cada A_j -> δ
                        gamma = production[len(A_j):]
                        
                        for delta in working_grammar[A_j]:
                            if delta == 'e':
                                # Si δ es epsilon, la nueva producción es solo γ
                                new_prod = gamma if gamma else 'e'
                            else:
                                new_prod = delta + gamma
                            new_productions.append(new_prod)
                        
                        substituted = True
                        break
            
            # Si no se sustituyó, mantener la producción original
            if not substituted:
                new_productions.append(production)
        
        # Actualizar las producciones de A_i
        working_grammar[A_i] = new_productions
        
        # Paso 3: Eliminar recursión izquierda inmediata de A_i
        result = eliminate_immediate_left_recursion(A_i, working_grammar[A_i], used_nonterminals)
        
        # Actualizar la gramática con los resultados
        del working_grammar[A_i]
        working_grammar.update(result)
        
        # Si se agregó un nuevo no terminal, agregarlo a la lista
        for new_nt in result.keys():
            if new_nt not in nonterminals:
                nonterminals.insert(i + 1, new_nt)
                n = len(nonterminals)
    
    return working_grammar

def print_grammar(grammar):
    """Imprime la gramática en el formato requerido."""
    # Mantener el orden de aparición
    for nonterminal in grammar.keys():
        productions_str = ' '.join(grammar[nonterminal])
        print(f"{nonterminal} -> {productions_str}")

def main():
    """Lee la entrada y procesa los casos."""
    n = int(input().strip())
    
    for case_num in range(n):
        k = int(input().strip())
        grammar = {}
        
        # Leer las k producciones manteniendo el orden
        for _ in range(k):
            line = input().strip()
            parts = line.split(' -> ')
            nonterminal = parts[0].strip()
            productions = parts[1].strip().split()
            grammar[nonterminal] = productions
        
        # Eliminar recursión izquierda
        result_grammar = eliminate_left_recursion(grammar)
        
        # Imprimir resultado
        print_grammar(result_grammar)
        
        # Línea en blanco entre casos (excepto después del último)
        if case_num < n - 1:
            print()

if __name__ == "__main__":
    main()
