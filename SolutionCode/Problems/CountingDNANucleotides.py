from Problems.Problem import Problem
from Components.NucleicAcids.DNA import DNA

class CountingDNANucleotides(Problem):
    def __init__(self):
        super().__init__() 

    def FindSolution(self, dataset):
        dna = DNA(dataset)
        return dna.NucleotideCount()
