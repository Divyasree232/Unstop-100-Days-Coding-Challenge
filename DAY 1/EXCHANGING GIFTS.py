def find_youngest_member(n, m, gifts):
    """
    Find the member who receives gifts from everyone but gives no gifts.
    
    Parameters:
        n (int): Number of family members
        m (int): Number of gifts exchanged
        gifts (list of tuples): List of tuples where each tuple contains two integers (a_i, b_i)
    Returns:
        int: The number that represents the youngest member of the family or -1 if no such member is found
    """
    # Track who gives gifts (outgoing edges)
    gives_gifts = set()
    
    # Track who receives gifts from whom (incoming edges)
    receives_from = [[] for _ in range(n + 1)]  # 1-indexed
    
    for a, b in gifts:
        gives_gifts.add(a)  # 'a' gives a gift to someone
        receives_from[b].append(a)  # 'b' receives a gift from 'a'
    
    # Find potential youngest members (those who never give any gifts)
    potential_youngest = []
    for member in range(1, n + 1):
        if member not in gives_gifts:
            potential_youngest.append(member)
    
    # Check each potential member
    candidates = []
    for youngest in potential_youngest:
        # The youngest should receive gifts from ALL other members
        # Other members = all members except the youngest themselves
        
        # Get set of members who gave gifts to the youngest
        received_from_set = set(receives_from[youngest])
        
        # All other members should be in received_from_set
        all_other_members = set(range(1, n + 1)) - {youngest}
        
        # Check if the youngest received gifts from all other members
        if all_other_members.issubset(received_from_set):
            candidates.append(youngest)
    
    # According to problem statement, there should be at most one such member
    if len(candidates) == 1:
        return candidates[0]
    else:
        return -1


def main():
    import sys
    input = sys.stdin.read
    data = input().strip().split()
    
    n = int(data[0])  # Number of family members
    m = int(data[1])  # Number of gifts exchanged
    
    gifts = []
    index = 2
    for _ in range(m):
        a_i = int(data[index])
        b_i = int(data[index + 1])
        gifts.append((a_i, b_i))
        index += 2
    
    # Call user logic function and print the output
    result = find_youngest_member(n, m, gifts)
    print(result)

if __name__ == "__main__":
    main()