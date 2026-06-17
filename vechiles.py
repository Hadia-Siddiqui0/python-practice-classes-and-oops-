class Vechiles:
    def __init__(self,model,year,speed,name):
        self.model=model
        self.year=year
        self.speed=speed
        self.name=name

    def start(self):
        print(f"{self.name} starts")

    def accelerate(self,voice):
        print(f"it accelrate {voice}")

    def stop(self):
        print(f"{self.name} stops")

class Car(Vechiles):
    def __init__(self,doors,aircondition,model,year,name,speed,):
        self.doors=doors
        self.aircondition=aircondition
        super().__init__(model,year,speed,name)

    def test(self):
        print(f"{self.name} has {self.doors} doors and it was made in {self.year} the model is {self.model}")

class Bike(Vechiles):
    def __init__(self, model, year, speed, name,wheels,handle):
        super().__init__(model, year, speed, name)
        self.wheels=wheels
        self.handle=handle

    def bike_test(self):
        print(f"{self.name} has {self.wheels} wheels and it is made on {self.year} and model is {self.model} and it has {self.handle} type")

Car_obj=Car(2,"chilled","bmw",2025,"porsches","20km/hr")
Car_obj.test()
Car_obj.start()
Car_obj.accelerate("boommmmmmm")
Car_obj.stop()

Bike_obj=Bike("yzf",2008,"257km/h","r6",2,"clip-on")
Bike_obj.bike_test()
Bike_obj.start()
Bike_obj.accelerate("shooooooooo")
Bike_obj.stop()