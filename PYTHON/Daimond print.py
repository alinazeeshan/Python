def print_diamond(n):
    # """Prints a diamond pattern where n is the max width (must be odd)."""
    if n % 2 == 0:
        print("Input must be an odd number for a clean diamond.")
        return

    c = n // 2

   
    for i in range(n):
       
        dist = abs(c - i)

        s = " " * dist
        
        asterisk = "*" * (n - 2 * dist)
        
        print(s + asterisk)


print_diamond(7)























