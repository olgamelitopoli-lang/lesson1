class Human:
    def __init__(self,name="Human"):
        self.name = name

class Auto:
    def __init__(self,brand):
        self.brand = brand
        self.passengers = []
    def passanger(self,Human):
        self.passengers.append(Human)

    def print_passenger(self):
        if self.passengers:
            print(f"Пасажири {self.brand}:")
            for p in  self.passangers:
                print(p.name)
        else:
            print(f"y {self.brand}немає пасажирів")

nick = Human ("Nick")
kate = Human("Kate")
car = Auto("Macedes")

misha=Human("Misha")
bodya=Human("Bodya")
car1=Auto("BMW")
car.add_passenger(nick)
car.add_passenger(kate)
car.print_passengers()
car1.add_pasengers(misha)
car1.add_pasengers(bodya)
car1.print_passenger()
