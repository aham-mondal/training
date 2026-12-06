class Animal:
    def __init__(self, name):
        self.name=name

    def eat(self):
        print(f"This {self.name} is eating")

    def sleep(self):
        print(f"This {self.name} is sleeping")

class Prey(Animal):
    def flee(self):
        print(f"This {self.name} is fleeing")

class Predator(Animal):
    def hunt(self):
        print(f"This {self.name} is hunting.")

class Rabbit(Prey):
    pass

class Hawk(Predator):
    pass

class Fish(Prey, Predator):
    pass

rabbit=Rabbit("BUGS")
hawk=Hawk("TONY")
fish=Fish("NEMO")

rabbit.eat()
rabbit.sleep()
rabbit.flee()

print()

hawk.eat()
hawk.sleep()
hawk.hunt()

print()

fish.eat()
fish.sleep()
fish.flee()
fish.hunt()
