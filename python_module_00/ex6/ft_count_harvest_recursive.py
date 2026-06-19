

def ft_count_harvest_recursive(day: int = None):
    if (day is None):
        day = int(input("Days until harvest: "))
        ft_count_harvest_recursive(day)
        print("Harvest time!")
        return
    if (day > 0):
        ft_count_harvest_recursive(day - 1)
        print(f"Day {day}")
