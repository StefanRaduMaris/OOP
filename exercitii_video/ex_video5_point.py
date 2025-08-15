

import math

class Point():
    def __init__(self,point_X,point_Y):
        self.__point_X = point_X
        self.__point_Y = point_Y

    #inlocuim setter si getter cu proprietati
    @property 
    def x(self):
        return self.__point_X
    
    @x.setter
    def x(self , new_x):
        if isinstance(new_x,int):
            self.__point_X = new_x


    @property 
    def y(self):
        return self.__point_Y
    
    @y.setter
    def y(self , new_y):
        if isinstance(new_y,int):
            self.__point_Y = new_y

    #diferenta o vedem mai jos adica in loc de functia obisnuita(cea cu #) avem :
    # def move(self,new_x,new_y):
    #     self.__point_X = new_x
    #     self.__point_Y = new_y
    #deci in loc sa scriem in continuare cu __point_X sau y folosim x sau y 

    def __str__(self):
        return f'Coordonatele punctului sunt ( {self.x} , {self.y}) '

    def show(self):
        return print(self)

    
    def move(self,new_x,new_y):
        self.x = new_x
        self.y = new_y

    def setToOrigin(self):
        self.__point_X = 0
        self.__point_Y = 0
    
    def dist(self,obj_a):
        # rezultat_x = self.__point_X - obj_a.__point_X
        # rezultat_y = self.__point_Y - obj_a.__point_Y
        # return f'Distanta este {rezultat_x} pe axa X si {rezultat_y} pe axa Y' gresit :))
        d = math.sqrt((self.x-obj_a.x)**2 + (self.y-obj_a.y)**2)
        return d

p1 = Point(10,15)
p2 = Point(9,4)

p1.show()
p2.move(15,25)
p2.show()
#p1.setToOrigin()


print(p1.dist(p2))