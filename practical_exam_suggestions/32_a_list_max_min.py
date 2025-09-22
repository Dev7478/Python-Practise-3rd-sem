def maxmin(l1):
        print(f"Maximum from the given list {max(l1[0:n])}")
        print(f"Minimum from the given list {min(l1[0:n])}")


n = int(input("Enter number of elements: "))
l1 = []
for i in range(0, n):
    # Take input of ith element as x.
    x = input("enter element:".format(i + 1))
    # Append 'x' to the list.
    l1.append(x)
maxmin(l1)
