from abc import ABC, abstractmethod

from fly_behaviour import FlyBehaviour

class Duck(ABC):
    def __init__(self, fly_behaviour: FlyBehaviour):
        self._fly_behaviour = fly_behaviour

    @abstractmethod
    def display(self):
        pass
    
    @abstractmethod
    def perform_fly(self):
        pass

    @abstractmethod
    def perform_quack(self):
        pass
    
    def swim(self):
        print("All ducks float, even decoys!")


class MallardDuck(Duck):
    def display(self):
        print("I'm a real Mallard duck")

    def perform_fly(self):
        self._fly_behaviour.fly()

    def perform_quack(self):
        print("Quack")