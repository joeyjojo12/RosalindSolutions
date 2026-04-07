from abc import ABC, abstractmethod

class Problem(ABC):
    def __init__(self):
        pass

    @abstractmethod
    def FindSolution(dataset):
        pass
