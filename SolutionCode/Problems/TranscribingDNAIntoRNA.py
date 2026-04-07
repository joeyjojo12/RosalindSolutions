from Problems.Problem import Problem
from Components.NucleicAcids.RNA import RNA

class TranscribingDNAIntoRNA(Problem):
    def __init__(self):
        super().__init__() 

    def FindSolution(self, dataset):
        rna = RNA(dataset) # This constructor automatically changes T to U
        return rna.getString()
