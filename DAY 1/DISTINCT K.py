# Enter your code here. Read input from STDIN. Print output to STDOUT
def find_kth_unique_string(N, strings, k):
    """
    Find the kth unique string in order of first occurrence.
    
    Parameters:
        N (int): Number of strings
        strings (list): List of N strings
        k (int): The kth unique string to find
    
    Returns:
        str: The kth unique string or "-1" if less than k unique strings exist
    """
    # Dictionary to store frequency of each string
    frequency = {}
    
    # Count frequency of each string
    for s in strings:
        frequency[s] = frequency.get(s, 0) + 1
    
    # Get unique strings in order of first occurrence
    unique_strings = []
    seen = set()
    
    for s in strings:
        if s not in seen and frequency[s] == 1:
            unique_strings.append(s)
            seen.add(s)
    
    # Check if k is within bounds
    if k <= len(unique_strings):
        return unique_strings[k - 1]  # k is 1-indexed
    else:
        return "-1"


def main():
    import sys
    input = sys.stdin.read
    data = input().splitlines()
    
    if not data:
        return
    
    N = int(data[0].strip())
    strings = []
    
    # Read N strings
    for i in range(1, N + 1):
        strings.append(data[i].strip())
    
    # Read k (next line after the strings)
    k = int(data[N + 1].strip())
    
    # Call function and print result
    result = find_kth_unique_string(N, strings, k)
    print(result)


if __name__ == "__main__":
    main()