# multiple inheritance = inherit from more tham one parent class
#                        C(A, B)

# multilevel inheritance = inherit from a parent which inherits from another parent
#                          C(B) <- B(A) <- A

class Prey:
    def flee(self):
        print("This animal is fleeing")

class Predator:
    def hunt(self):
        print("This animal is hunting.")

class Rabbit(Prey):
    pass

class Hawk(Predator):
    pass

class Fish(Prey, Predator):
    pass

rabbit=Rabbit()
hawk=Hawk()
fish=Fish()

rabbit.flee() # rabbit obj has access to flee method only as it inherits Prey class, but not hunt method

hawk.hunt() # hawk obj has access to hunt method only as it inherits Predator class, but not flee method

fish.flee()
fish.hunt() # fish obj has access both flee and hunt as it has multiple inheritance