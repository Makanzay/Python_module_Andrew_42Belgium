#! /usr/bin/env python3


class Plant:
    """Class of a plant in the garden."""
    class stats:
        def __init__(self) -> None:
            self.grow_calls: int = 0
            self.age_calls: int = 0
            self.show_calls: int = 0

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self.height: float = height
        self.agee: int = age
        self._stats: Plant.stats = Plant.stats()

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.agee} days old")
        self._stats.show_calls += 1

    def grow(self, growth: float) -> None:
        self.height += growth
        self._stats.grow_calls += 1

    def age(self, days: int) -> None:
        self.agee += days
        self._stats.age_calls += 1

    def get_data(self) -> None:
        print("Current state: ", end="")
        self.show()

    def display_stats(self) -> None:
        print("Stats:", end=" ")
        print(f"{self._stats.grow_calls} grow,", end=" ")
        print(f"{self._stats.age_calls} age,", end=" ")
        print(f"{self._stats.show_calls} show")

    @staticmethod
    def is_yearly_plant(days: int) -> bool:
        return days >= 365

    @classmethod
    def create_anonymous_plant(cls) -> "Plant":
        return cls("Anonymous", 0.0, 0)


class Flower(Plant):
    """Class of a flower in the garden."""

    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color: str = color
        self._bloomed: bool = False

    def bloom(self) -> None:
        self._bloomed = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if self._bloomed:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet.")


class Seed(Flower):
    """Class of a seed in the garden."""

    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age, color)
        self.seeds: int = 0

    def bloom(self) -> None:
        super().bloom()
        self.seeds += 42

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seeds}")


class Tree(Plant):
    """Class of a tree in the garden."""
    class stat_shade:
        def __init__(self) -> None:
            self.stats_shade_calls: int = 0

    def __init__(self, name: str, height: float, age: int, t_d: float) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter: float = t_d
        self._stat_shade: Tree.stat_shade = Tree.stat_shade()

    def produce_shade(self) -> None:
        self._stat_shade.stats_shade_calls += 1
        print(f"Tree {self.name} now produces shade"
              f" of {self.height}cm long and {self.trunk_diameter}cm wide.")

    def show(self) -> None:
        super().show()
        print(f"Trunk Diameter: {self.trunk_diameter}cm")

    def display_stats(self) -> None:
        super().display_stats()
        print(f"{self._stat_shade.stats_shade_calls} shade")


class Vegetable(Plant):
    """Class of a vegetable in the garden."""

    def __init__(self, nm: str, h: float, ag: int, h_s: str, n_v: int) -> None:
        super().__init__(nm, h, ag)
        self.harvest_season: str = h_s
        self.nutritional_value: int = n_v

    def show(self) -> None:
        super().show()
        print(f"Harvest Season: {self.harvest_season}")
        print(f"Nutritional Value: {self.nutritional_value}")

    def age(self, days: int) -> None:
        super().age(days)
        if self.agee >= 30:
            self.nutritional_value += 10

    def grow(self, growth: float) -> None:
        super().grow(growth)
        if self.height >= 35.0:
            self.nutritional_value += 10


def display_stats(plant: Plant) -> None:
    plant.display_stats()


def main() -> None:
    print("=== Garden Statistics ===")
    print("== Check year-old")
    print(f"Is 30 days more than a year? {Plant.is_yearly_plant(30)}")
    print(f"Is 400 days more than a year? {Plant.is_yearly_plant(400)}")
    print("\n")

    print("== Flower")
    rose = Flower("Rose", 15.0, 10, "Red")
    rose.show()
    print("[statistics for Rose]")
    display_stats(rose)
    print("[asking the Rose to grow and bloom]")
    rose.bloom()
    rose.grow(8.0)
    rose.show()
    print("[statistics for Rose]")
    display_stats(rose)

    print("\n== Tree")
    tree = Tree("Oak", 200.0, 365, 5.0)
    tree.show()
    print("[statistics for Oak]")
    display_stats(tree)
    print("[asking the Oak to produce shade]")
    tree.produce_shade()
    print("[statistics for Oak]")
    display_stats(tree)

    print("\n== Seed")
    seed = Seed("Sunflower", 80.0, 45, "Yellow")
    seed.show()
    print("[make sunflower grow, age and bloom]")
    seed.grow(30.0)
    seed.age(20)
    seed.bloom()
    seed.show()
    print("[statistics for Sunflower]")
    display_stats(seed)

    print("\n== Anonymous")
    anonyme_plant = Plant.create_anonymous_plant()
    anonyme_plant.show()
    print("[statistics for Anonymous]")
    display_stats(anonyme_plant)


if __name__ == "__main__":
    main()
