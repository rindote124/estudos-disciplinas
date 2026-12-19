def fibonacci_vetor(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    
    sequencia = [0, 1] 
    
    for i in range(2, n):
        proximo_fib = sequencia[i-1] + sequencia[i-2] #ultimo e penultimo 
        sequencia.append(proximo_fib)
        
    return sequencia

n_elementos = 10
resultado_vetor = fibonacci_vetor(n_elementos)
print(f"Fibonacci (Vetor - {n_elementos} elementos): {resultado_vetor}") 



def fibonacci_recursivo_elemento(n):
    if n <= 0:  # infinitamente 
        return 0  
    elif n == 1:
        return 1  
    else:
        return fibonacci_recursivo_elemento(n-1) + fibonacci_recursivo_elemento(n-2)

def fibonacci_recursivo_sequencia(n):
    if n <= 0:
        return []
        
    sequencia = []
    for i in range(n):
        sequencia.append(fibonacci_recursivo_elemento(i))
        
    return sequencia


n_elementos = 10
resultado_recursivo = fibonacci_recursivo_sequencia(n_elementos)
print(f"Fibonacci (Recorrência - {n_elementos} elementos): {resultado_recursivo}")

#penultimo + ultimo fibonacci 