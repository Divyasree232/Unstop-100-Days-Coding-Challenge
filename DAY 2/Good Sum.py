def good_sum(N, A):
    stack = []
    for val in A:
        if val >= 0:
            stack.append(val)
        else:
            need = -val
            total = 0
            # Pop until total >= need
            while stack and total < need:
                total += stack.pop()
            # Push abs(val) regardless of whether total >= need or not
            # because we replace the negative with its absolute
            # If total < need, we removed all before it, so push new value
            # If total >= need, we just push new value after removal
            stack.append(need)
    return sum(stack)

def main():
    import sys
    input = sys.stdin.read
    data = input().strip().split()
    
    N = int(data[0])
    A = list(map(int, data[1:]))
    
    result = good_sum(N, A)
    print(result)

if __name__ == "__main__":
    main()