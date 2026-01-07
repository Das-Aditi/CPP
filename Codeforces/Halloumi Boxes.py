# HALLOUMI BOXES

# k = Length of maximum reverse of sub-array 
# n = number of boxes 

# Length of Sub-array = ( n - k + 1 )

# Let t be the number of test cases to be solved

t=int(input())

for _ in range(t):
    n,k=map(int,input().split())
    a=list(map(int,input().split()))
    
    if k>=2 or a == sorted(a):
        print("YES")
    else:
        print("NO")
    