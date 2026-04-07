from Problems.Problem import Problem
from Components.NucleicAcids.DNA import DNA

class ComplementingAStrandOfDNA(Problem):
    def __init__(self):
        super().__init__() 

    def FindSolution(self, dataset):
        dna = DNA(dataset)
        return dna.ReverseCompliment()
