def calculate_pairs(n, arr):
    """
    Write your logic here.
    Parameters:
        n (int): The size of the array
        arr (list): List of integers representing the elements of the array
    Returns:
        int: The required number of pairs based on the problem statement
    """
    y = [0]
    for i in range(n):
        y.append(y[i] + arr[i])
    
    from collections import defaultdict

    rd = defaultdict(int)

    for i in range(n):
        for j in range(i+1,n+1):
            m = y[j] - y[i]
            rd[m] += 1
    
    res = 0

    for div in range(n):
        for j in range(div+1,n+1):
            m = y[j] - y[div]
            rd[m] -= 1
            if rd[m] == 0:
                del rd[m]
    
        for j in range(div+1):
            p = y[div+1] - y[j]
            if p in rd:
                res += rd[p]
    
    return res

def main():
    import sys
    input = sys.stdin.read
    data = input().strip().split()
    n = int(data[0])  # The first line of input, integer N
    arr = list(map(int, data[1:n+1]))  # The second line of input, N space-separated integers
    result = calculate_pairs(n, arr)
    print(result)

if __name__ == "__main__":
    main()