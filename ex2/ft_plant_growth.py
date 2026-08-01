#!/usr/bin/env python3

class Plant:
    name = "Rose"
    height = 25.0
    age = 30

    def grow(self):
        self.height = round(self.height + 0.8, 1)

    def age_one_day(self):
        self.age += 1

    def show(self):
        print(f"{self.name}: {self.height}cm, {self.age} days old")


def main():
    rose = Plant()
    initial_height = rose.height

    print("=== Garden Plant Growth ===")
    rose.show()

    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.grow()
        rose.age_one_day()
        rose.show()

    total_growth = round(rose.height - initial_height, 1)
    print(f"Growth this week: {total_growth}cm")


if __name__ == "__main__":
    main()
