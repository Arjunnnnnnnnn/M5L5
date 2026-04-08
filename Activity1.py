from abc import ABC, abstractmethod
class first(ABC):
    def one(self):
        print('hello')
    @abstractmethod
    def second(self):
        print('This is an abstract method.')

class normal(first):
    def second(self):
        print('This is an abstract method.')


obj2=normal()
obj2.second()
obj2.one()