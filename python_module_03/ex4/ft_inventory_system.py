#! /usr/bin/env python3

# ex4/ft_inventory_system.py
import sys


def main() -> None:
    print("=== Inventory System Analysis ===")

    inventory: dict[str, int] = {}
    for arg in sys.argv[1:]:
        if ':' not in arg:
            print(f"Error - invalid parameter '{arg}'")
            continue
        try:
            item: str
            qty: int
            item, qty_str = arg.split(':', 1)
            qty = int(qty_str)
            if item in inventory:
                print(f"Redundant item '{item}' - discarding")
            else:
                inventory[item] = qty
        except ValueError:
            print(f"Quantity error for '{item}': "
                  f"invalid literal for int() with base 10: '{qty_str}'")

    print(f"Got inventory: {inventory}")

    if inventory:
        items: list[str] = list(inventory.keys())
        print(f"Item list: {items}")
        total: int = sum(inventory.values())
        print(f"Total quantity of the {len(items)} items: {total}")

        for item, qty in inventory.items():
            perc: float = (qty / total) * 100
            print(f"Item {item} represents {perc:.1f}%")

        tuples_r = [(quantite, objet) for objet, quantite in inventory.items()]

        quantite_most, most = max(tuples_r)
        quantite_least, least = min(tuples_r)

        print(f"Item most abundant: {most} with quantity {quantite_most}")
        print(f"Item least abundant: {least} with quantity {quantite_least}")

        inventory["magic_item"] = 1
        print(f"Updated inventory: {inventory}")
    else:
        print("Inventory is empty at start ;)")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram interrupted by user")
    except Exception as e:
        print(f"Unexpected error: {e}")
