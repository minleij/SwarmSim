class Coord:
    def __init__(self, x, y) -> None:
        self.__x = x
        self.__y = y

    @staticmethod
    def from_tup(tup2d : tuple):
        return Coord(tup2d[0], tup2d[1])
    
    def to_tup(self):
        return (self.__x, self.__y)

    @property
    def x(self):
        return self.__x

    @x.setter
    def temperature(self, value):
        self.__x = value
    
    @property
    def y(self):
        return self.__y

    @y.setter
    def temperature(self, value):
        self.__y = value
    

    def add(self, other, p = False):
        if p:
            print("adding: ", self, " to ", other)
        if isinstance(other, tuple):
            assert len(other) == 2, f"TUPLE HAS WRONG AMOUNT OF ELEMENTS, Len Must be 2 but is: {len(other)}"
            self.__x += other[0]
            self.__y += other[1]
        elif isinstance(other, Coord):
            self.__x += other.x
            self.__y += other.y
        if p:
            print("result: ", self)
        return self
    

    def __str__(self) -> str:
        return f"{self.to_tup()}"




if __name__ == "__main__":
    coord = Coord.from_tup((0,0))
    print(coord.x, coord.y, coord.to_tup())

    coord2 = Coord(1,1)
    print(coord2)
    coord.add((1,1))
    print(coord)
    coord2.add(coord)
    print(coord2)
