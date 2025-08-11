def pushZeroes(a,a_size):
    
    zero = 0
    nonzero = 0
    
    while nonzero != a_size:
        if a[nonzero] != 0:
            a[nonzero], a[zero] = a[zero], a[nonzero]
            zero += 1
        nonzero += 1
        
        
a = [1,0,355,23,0,0,2,1,5,0,0,9]
a_size = len(a)
print(a)
pushZeroes(a,a_size)
print(a)            