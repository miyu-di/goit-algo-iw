import random
import math

def sphere_function(x):
    return sum(xi ** 2 for xi in x)

def hill_climbing(func, bounds, iterations=1000, epsilon=1e-6):
    current_pos = [random.uniform(b[0], b[1]) for b in bounds]
    current_val = func(current_pos)
    
    for _ in range(iterations):
        next_pos = [max(b[0], min(b[1], p + random.uniform(-0.1, 0.1))) 
                    for p, b in zip(current_pos, bounds)]
        next_val = func(next_pos)
        
        if next_val < current_val:
            if abs(current_val - next_val) < epsilon:
                break
            current_pos, current_val = next_pos, next_val
            
    return current_pos, current_val

def random_local_search(func, bounds, iterations=1000, epsilon=1e-6):
    best_pos = [random.uniform(b[0], b[1]) for b in bounds]
    best_val = func(best_pos)
    
    for _ in range(iterations):
        candidate_pos = [random.uniform(b[0], b[1]) for b in bounds]
        candidate_val = func(candidate_pos)
        
        if candidate_val < best_val:
            if abs(best_val - candidate_val) < epsilon:
                best_pos, best_val = candidate_pos, candidate_val
                break
            best_pos, best_val = candidate_pos, candidate_val
            
    return best_pos, best_val

def simulated_annealing(func, bounds, iterations=1000, temp=1000, cooling_rate=0.95, epsilon=1e-6):
    current_pos = [random.uniform(b[0], b[1]) for b in bounds]
    current_val = func(current_pos)
    
    best_pos = current_pos
    best_val = current_val
    
    for _ in range(iterations):
        if temp < epsilon:
            break
            
        next_pos = [max(b[0], min(b[1], p + random.uniform(-0.5, 0.5))) 
                    for p, b in zip(current_pos, bounds)]
        next_val = func(next_pos)
        
        delta = next_val - current_val
        
        if delta < 0 or random.random() < math.exp(-delta / temp):
            current_pos, current_val = next_pos, next_val
            if current_val < best_val:
                best_pos, best_val = current_pos, current_val
        
        temp *= cooling_rate
        
    return best_pos, best_val

if __name__ == "__main__":
    bounds = [(-5, 5), (-5, 5)]

    print("Hill Climbing:")
    hc_solution, hc_value = hill_climbing(sphere_function, bounds)
    print(f"Розв'язок: {hc_solution} Значення: {hc_value}")

    print("\nRandom Local Search:")
    rls_solution, rls_value = random_local_search(sphere_function, bounds)
    print(f"Розв'язок: {rls_solution} Значення: {rls_value}")

    print("\nSimulated Annealing:")
    sa_solution, sa_value = simulated_annealing(sphere_function, bounds)
    print(f"Розв'язок: {sa_solution} Значення: {sa_value}")