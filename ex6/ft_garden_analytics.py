#!/usr/bin/env python3

class Plant:
    def __init__(self, name, height, age,) -> None:
        self.name = name
        self.height = height
        self.age = age
        self.stats = Plant.Stats()
        

    class Stats:
        def __init__(self):
            self.grow_calls = 0
            self.show_calls = 0
            self.age_calls = 0


    def grow(self):
        self.height += 1
        self.stats.grow_calls += 1

    def show(self):
        self.stats.show_calls += 1
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def age_one_day(self):
        self.stats.age_calls += 1
        self.age += 1

    @staticmethod
    def is_older_than_year(age):
        return (age > 365)

    @classmethod
    def create_anonymous(cls):
        return (cls("Unknown plant", 0.0, 0))

class Flower(Plant):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self.color = color
        self.is_blooming = False

    def bloom(self):
        self.is_blooming = True

    def show(self):
        super().show()
        print(f"Color: {self.color}")

        if self.is_blooming:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")

class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self.stats.shade_calls = 0

    def produce_shade(self):
        self.stats.shade_calls += 1
        print(f"Tree {self.name} now produces a shade of {self.height}cm long and {self.trunk_diameter}cm wide.")

    def show(self):
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")





class Seed(Flower):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age, color)
        self.seeds = 0

    def bloom(self):
        super().bloom()
        self.seeds = 42

    def show(self):
        super().show()
        print(f"Seeds: {self.seeds}")


def display_stats(plant):
    print (f"Statistics for {plant.name}:")
    print (f"- grow called {plant.stats.grow_calls} times")
    print (f"- age called {plant.stats.age_calls} times")
    print (f"- show called {plant.stats.show_calls} times")

    if hasattr(plant.stats, "shade_calls"):
        print(f"- shade called {plant.stats.shade_calls} times")
                

if __name__ == "__main__":

    print("=== Garden statistics ===")

    print ("=== Check year-old")

    print (f"30 days is older than year: {Plant.is_older_than_year(30)}")
    print (f"400 days is older than year: {Plant.is_older_than_year(400)}")

