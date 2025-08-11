def maxOnes(a,a_size):
    
    counter = 0
    max_Ones = 0
    
    for i in range(0,a_size):
        if a[i] == 0:
            counter = 0
        else:
            counter += 1
            max_Ones = max(max_Ones, counter)
            
    return max_Ones

arr = [1,1,0,0,0,0,1,1,1,0,1,1,1,1,1]
print(f"Array : {arr} \nMaximum number of consecutive 1's : {maxOnes(arr,len(arr))}")