# 1. Name:
#      Gabriel Wargha
# 2. Assignment Name:
#      Lab 13 : Segregation Sort Program
# 3. Assignment Description:
#      Sort a list using segregation sort method 
# 4. What was the hardest part? Be as specific as possible.
#      Understand the pseudocode logic was the hardest part for me. 
#      I based my solution on brother Helfrige pseudocode
# 5. How long did it take for you to complete the assignment?
#    2h


def segregate(array, i_begin, i_end):
    if i_begin == i_end:
        return i_begin
    
    
    i_pivot = (i_begin + i_end) // 2
    i_up = i_begin
    i_down = i_end
    
    while i_up < i_down:
        
        while i_up < i_down and array[i_up] < array[i_pivot]:
            i_up += 1
        
        while i_up < i_down and array[i_down] >= array[i_pivot]: 
             i_down -= 1

        if i_up < i_down:
            
            if i_down == i_pivot:
                i_pivot = i_up
                
            elif i_up == i_pivot:
                i_pivot = i_down
            
            
            temp = array[i_up]
            array[i_up] = array[i_down]
            array[i_down] = temp
    
    temp = array[i_up]
    array[i_up] = array[i_pivot]
    array[i_pivot] = temp
    
    return i_up


def sort_recursive(array, i_begin, i_end):
    
    if i_end - i_begin < 1 or i_end < 0:
        return
    
    i_pivot = segregate(array, i_begin, i_end)
    
    sort_recursive(array, i_begin, i_pivot -1)
    sort_recursive(array, i_pivot + 1, i_end)
    
    

if __name__ == "__main__":
    numbers = [1, 5, 3, 4, 2, 34, 12]
    sort_recursive(numbers, 0, len(numbers) - 1)
    print(numbers) 
