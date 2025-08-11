arr = [1, 2, 3, 4, 5]
k = 2  

n = len(arr)
k = k % n  

for _ in range(k):
    temp = arr.pop(0)  
    arr.append(temp)   

print("Rotated list:", arr)
