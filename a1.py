def ways(stairs):
    if stairs < 0:
        return 0
    
    if stairs == 0:
        return 1
    two_step = 0
    one_step = 0

    if stairs >= 2:
        two_step = ways(stairs - 2)
    one_step = ways(stairs - 1)

    return two_step + one_step

stairs = int(input("Enter the number of steps: "))
print("Number of ways to climb: ", ways(stairs))