import random

class Slime():
    def __init__(self, mark, footprint):
        self.__distance = 0
        self.__mark = mark
        self.__footprint = footprint

    @property
    def distance(self):
        return self.__distance

    def run(self):
        self.__distance += random.randint(-1, 3)
        print(self.__footprint * self.__distance + self.__mark)
