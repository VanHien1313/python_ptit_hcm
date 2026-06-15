f = [0, 1]
for i in range(2, 93): 
    f.append(f[i-1] + f[i-2])

for _ in range(int(input())):
    a, b = map(int, input().split())
    
    # Tối ưu: Dùng slicing f[a:b+1] và dấu * để in toàn bộ các số cách nhau bởi dấu cách
    print(*f[a:b+1])