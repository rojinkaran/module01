#!/usr/bin/env/ python3

class Plant:
    def __init__(self, name: str, height: float, age: int):
        self._name = name
        self._height = height
        self._age = age

        print(f"Plant created: {self._name}:"
              f" {self._height}cm, {self._age} days old")

    def get_height(self):
        return self._height

    def get_age(self):
        return self ._age

    def set_height(self, value):
        if value < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = float(value)
            print(f"Height updated: {value}cm")

    def set_age(self, value):
        if value < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = value
            print(f"Age updated: {value} days")

    def show_state(self):
        print(f"Current state: {self._name}:"
              f" {self._height}cm, {self._age} days old")


def main():
    print("=== Garden Security System ===")

    rose = Plant("Rose", 15.0, 10)
    print()

    rose.set_height(25)
    rose.set_age(30)
    print()

    rose.set_height(-10)
    rose.set_age(-5)
    print()

    rose.show_state()


if __name__ == "__main__":
    main()
