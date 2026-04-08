from abc import ABC, abstractmethod
class animal(ABC):
    @abstractmethod
    def char(self):
        pass
class human(animal):
    def char(self):
        print('Human has two legs.')
class dog(animal):
    def char(self):
        print('Dog is mans best friend.')

aadmi=human()
kutta=dog()
aadmi.char()
kutta.char()