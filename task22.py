import sys

# def sum_edges(numbers):
#     sum = 0
#     for i in numbers:
#         sum = sum + i
#     return sum

def main():
    users = sys.stdin.readline().split()
    movies = sys.stdin.readline().split()

    edges = 0
    for line in sys.stdin:
        row = line.split()
        edges = edges + int(row[1])

    if (len(users) * len(movies)) == edges:
        print("YES")
    else :
        print("NO")


if __name__ == '__main__':
    main()
