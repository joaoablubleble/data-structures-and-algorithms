def fibonacci_sequence(n): 
    def aux_fibonacci(m): 
        if m <= 0: 
            return 0 
        elif m == 1: 
            return 1 
        else: 
            return aux_fibonacci(m - 1) + aux_fibonacci(m - 2) 
     
    sequence = [] 
    for i in range(n + 1): 
        sequence.append(aux_fibonacci(i)) 
     
    print("Sequência de Fibonacci até", n, ":", ', '.join(map(str, sequence))) 
    return sequence[-1] 
 
# Exemplo de uso 
fibonacci_sequence(4)  
fibonacci_sequence(6)