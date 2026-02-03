from collections import deque

def solve_jug_problem(jug1_capacity, jug2_capacity, target):
  
    visited = set()
    queue = deque([((0, 0), [])])
    
    while queue:
        (current_jug1, current_jug2), steps = queue.popleft()
        
        if current_jug1 == target or current_jug2 == target:
            return steps + [(current_jug1, current_jug2)]
        
        state = (current_jug1, current_jug2)
        if state in visited:
            continue
        visited.add(state)
        
        queue.append(((jug1_capacity, current_jug2), steps + [(current_jug1, current_jug2)]))
        
        queue.append(((current_jug1, jug2_capacity), steps + [(current_jug1, current_jug2)]))
        
        queue.append(((0, current_jug2), steps + [(current_jug1, current_jug2)]))

        queue.append(((current_jug1, 0), steps + [(current_jug1, current_jug2)]))
        
        pour_amount = min(current_jug1, jug2_capacity - current_jug2)
        queue.append(((current_jug1 - pour_amount, current_jug2 + pour_amount), steps + [(current_jug1, current_jug2)]))
        

        pour_amount = min(current_jug2, jug1_capacity - current_jug1)
        queue.append(((current_jug1 + pour_amount, current_jug2 - pour_amount), steps + [(current_jug1, current_jug2)]))
    
    return None

result = solve_jug_problem(4, 3, 2)

if result:
    print("Steps to measure 2 litres:")
    for i, (jug1, jug2) in enumerate(result):
        print(f"Step {i}: Jug1 = {jug1}L, Jug2 = {jug2}L")
else:
    print("No solution found!")