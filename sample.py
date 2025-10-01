# import heapq
# li=[1,3,6,2,4,7,5]
# l=[]
# heapq.heapify(l)
# for i in li:
#     heapq.heappush(l,i)
# print(l)

# i=0
# j=0
# bli=((i//3)*3)+3
# blj=((j//3)*3)+3


# print(bli,blj)

# n, m = map(int, input().split())  # Correct input parsing

# ho = list(map(int, input().split()))
# he = list(map(int, input().split()))

# ma = 0  # Maximum of minimum distances

# for i in ho:
#     mi = float("inf")  # Start with a large value

#     for j in he:
#         mi = min(mi, abs(j - i))  # Find the closest `j` for each `i`

#     ma = max(ma, mi)  # Track the maximum of these minimum differences

# print(ma)  # Print the final result


# nums=[1,2,3]
# def backtrack(path):
#     if len(path)==len(nums):
#         result.append(path.copy())
#         return
#     for num in nums:
#         if num not in path:
#             path.append(num)
#             backtrack(path)
#             path.pop()
# result = []
# backtrack([])
# print(result) 

# import atexit
# atexit.register(lambda : open('display_runtime.txt', 'w').write('0'))

# board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
# word = "ABCCED"
# def exist(board,word):
#     r=len(board)
#     c=len(board[0])
#     l=len(word)
#     dir=[(0,1),(1,0),(-1,0),(0,-1)]
#     k=False
#     def dfs(i,j,mat,wi):
#         mat[i][j]=0
#         if wi==len(word)-1:
#             print(True)
#             print("hello")
#             return True
#         for dr,dc in dir:
#             nr=dr+i
#             nc=dc+j
#             if 0<=nr<r and 0<=nc<c and mat[nr][nc]==word[wi+1]:
#                 dfs(nr,nc,mat,wi+1)
#     for i in range(r):
#         for j in range(c):
#             if board[i][j]==word[0]:
#                 mat=[i for i in board]
#                 print(dfs(i, j, mat, 0))         
#     return False
# exist(board=board,word=word)    






# import time
# ti=time.perf_counter()
# s="gingerma"
# s2="germany"
# r=len(s)
# c=len(s2)
# m=0
# ind=0
# dp = [[0]*(c+1) for _ in range(r + 1)]
# for i in range(1,r+1):
#     for j in range(1,c+1):
#         if s[i-1]==s2[j-1]:
#             dp[i][j]=dp[i-1][j-1]+1
#             d=dp[i][j]
#             if d>m:
#                 m=d
#                 ind=i-m
# print(s[ind:ind+m])
# print(m)
# print(time.perf_counter()-ti)





















# n=int(input())
# c=0
# def rec(n):
#     global c
#     if n==0:
#         return 1
#     rec(n>>1)

#     c+=1
#     if n%2==1:
#         print(c)
# rec(n)

# s="hvhwvjfabcdefghijklmnopqrstuvwxyzsABCDEFGHIJKLMNOPQRSTUVWXYZ"
# n=len(s)
# bitmask=0
# bitmask2=0

# def rec(n):
#     global bitmask2,bitmask
#     if n==-1:
#         return
#     rec(n-1)
#     if s[n].isupper():
#         bitmask2 |= (1 << (ord(s[n]) - ord('A')))
#     else:
#         bitmask |= (1 << (ord(s[n]) - ord('a')))
# rec(n-1)
# if bitmask == (1 << 26) - 1 and bitmask2 == (1 << 26) - 1  :
#     print("True")
# else:
#     print("False")
    
# n=20
# v="abcde"
# vs=[1,5,10,6,4]
# length=len(v)
# for i in range(1,1<<length):
#     s=""
#     seat=0
#     for j in range(length):
#         if i&(1<<j):
#             s+=v[j]
#             seat+=vs[j]
#     if seat==n:
#         print(s)

# print(bin(0|(1<<0)))
# n=int(input())
# bin=""
# def rec(n):
#     global bin
#     if n==0:
#         return 1
#     rec(n//2)
#     bin+=str(n%2)
# rec(n)
# if len(bin)<4:
#     bin="0"*(4-len(bin))+bin
# binary_to_hex = {
#     "0000": "0",
#     "0001": "1",
#     "0010": "2",
#     "0011": "3",
#     "0100": "4",
#     "0101": "5",
#     "0110": "6",
#     "0111": "7",
#     "1000": "8",
#     "1001": "9",
#     "1010": "A",
#     "1011": "B",
#     "1100": "C",
#     "1101": "D",
#     "1110": "E",
#     "1111": "F",
# }
# c=0
# hex=""
# ss=""
# for i in bin:
#     c+=1
#     ss+=i
#     if c==4:
#         hex+=binary_to_hex[ss]
#         ss=""
#         c=0
# print(hex)
