def left_rotate(n):
    arr=[1,2,3,4,5]
    n=n%len(arr)
    return arr[n:]+arr[:n]

input("left-rotate(n) shift the elments lefts by n position ")
print("left_rotate(1)=",left_rotate(1))
print("left-rotate(2)=",left_rotate(2))

n=int(input("enter your number:"))
print("left_rotate(n)",left_rotate(n))