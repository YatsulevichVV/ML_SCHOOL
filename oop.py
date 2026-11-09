class Robot:
    # Конструктор
    def __init__(self, name, robot_type):
        self.name = name
        self.type = robot_type
        self.battery = 100
        self.x = 0
        self.y = 0

    # Преобразование к строке
    def __str__(self):
        return f'My name is {self.name}. I am {self.type}. My position is {self.x, self.y}. Level of power {self.battery}'

    def power(self):
        print(f'My power is {self.battery}')

    def up(self, n):
        if n >= 0:
            l = n + min(0, self.battery - n)
            self.y = self.y + l
            self.battery -= l

    def down(self, n):
        if n >= 0:
            l = n + min(0, self.battery - n)
            self.y = self.y - l
            self.battery -= l

    def right(self, n):
        if n >= 0:
            l = n + min(0, self.battery - n)
            self.x = self.x + l
            self.battery -= l

    def left(self, n):
        if n >= 0:
            l = n + min(0, self.battery - n)
            self.x = self.x - l
            self.battery -= l


class DeliveryRobot(Robot):

    def __init__(self, name):
        super().__init__(name, 'Delivery_robot')

    def delivery(self, vertices):
        i = 1
        for a, b in vertices:
            x = self.x
            y = self.y
            if a - x < 0:
                self.left(x - a)
            else:
                self.right(a - x)
            if b - y < 0:
                self.down(y - b)
            else:
                self.up(b - y)
            if self.battery >= 0 and self.x == a and self.y == b:
                print(f'Я доствил {i}-й груз')
                i += 1
            else:
                break


del_robot = DeliveryRobot('Боб')
del_robot.delivery([(100, 2), (2, 1)])
del_robot.power()
