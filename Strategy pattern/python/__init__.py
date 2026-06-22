from duck import MallardDuck
from fly_behaviour import FlyWithWings

if __name__ == "__main__":
    mallard_duck = MallardDuck(FlyWithWings())
    mallard_duck.display()
    mallard_duck.perform_fly()
    mallard_duck.perform_quack()
    mallard_duck.swim()