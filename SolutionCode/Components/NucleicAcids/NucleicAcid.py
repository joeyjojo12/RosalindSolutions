# The NucleicAcid class can be either DNA or RNA. This is an abstract class.
from abc import ABC, abstractmethod

class NucleicAcid(ABC):
    def __init__(self, NAString: str):
        self.NAString = NAString

    @abstractmethod
    def VerifyNucleotide(self, NAString):
        pass

    def NucleotideCount(self):
        return len(self.NAString)

    def getString(self):
        return self.NAString
