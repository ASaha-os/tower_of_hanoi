def tower_of_hanoi(n, source, destination, auxiliary):
    """
    Recursive function to solve Tower of Hanoi.
    :param n: Number of disks
    :param source: The rod we start from
    :param destination: The rod we want to move to
    :param auxiliary: The temporary rod used for transitions
    """
    # Base Case: If only one disk is left, move it directly
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return

    # Step 1: Move n-1 disks from source to auxiliary
    tower_of_hanoi(n - 1, source, auxiliary, destination)

    # Step 2: Move the nth (largest) disk from source to destination
    print(f"Move disk {n} from {source} to {destination}")

    # Step 3: Move the n-1 disks from auxiliary to destination
    tower_of_hanoi(n - 1, auxiliary, destination, source)

# Main Execution
if __name__ == "__main__":
    try:
        num_disks = int(input("Enter the number of disks: "))
        if num_disks < 1:
            print("Please enter a positive integer.")
        else:
            print(f"\nSteps to solve Tower of Hanoi with {num_disks} disks:")
            tower_of_hanoi(num_disks, 'A', 'C', 'B')
    except ValueError:
        print("Invalid input. Please enter a numerical value.")