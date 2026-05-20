def determine_color(s):
    """
    Write your logic here to determine the color based on the string s.
    Parameters:
        s (str): Input string representing a position.
    Returns:
        str: "Black" or "White" based on the problem statement.
    """
    # Extract column (letter) and row (number)
    col = s[0]  # 'a' to 'h'
    row = int(s[1])  # 1 to 8
    
    # Convert column letter to number (a=1, b=2, ..., h=8)
    col_num = ord(col) - ord('a') + 1
    
    # Check if sum of column number and row number is even or odd
    # If sum is even -> Black, if odd -> White
    if (col_num + row) % 2 == 0:
        return "Black"
    else:
        return "White"

def main():
    import sys
    input = sys.stdin.read
    s = input().strip()  # Read the input string
    
    # Call the user logic function and print the output
    result = determine_color(s)
    print(result)

if __name__ == "__main__":
    main()