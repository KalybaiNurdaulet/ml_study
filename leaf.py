import sys


def main():
    ans = []
    n = int(input())
    for i in range(n):
        row = list(map(int,sys.stdin.readline().split()))
        if sum(row) == 1:
            ans.append(i)
        
    for i in ans:
        print(i)




if __name__ == '__main__':
    main()
