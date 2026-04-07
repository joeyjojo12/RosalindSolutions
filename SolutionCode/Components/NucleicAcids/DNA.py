# DNA Class. This is a subclass of the NucleicAcid and inherits several methods.
# A DNA Object can be converted to an RNA object using the TranscribeToRNA method.
# Various string methods are implemented in this class for ease of use by certain problems, 
# but they're mostly simple modifications, like the reverse compliment, substring, etc.
# No complex algorithms should be implemented in this class or module.

import re

from Components.NucleicAcids.NucleicAcid import NucleicAcid

class DNA(NucleicAcid):

    DNA_NUCLEOTIDES         = "ACGT"
    DNA_REGEX               = '^[' + DNA_NUCLEOTIDES + ']+$'
    NUCLEOTIDE_COMPLIMENTS  = {'A':'T', 'C':'G', 'G':'C', 'T':'A'}

    def __init__(self, NAString):

        # Make sure DNA string is valid
        if(self.VerifyNucleotide(NAString.upper()) == False):
            raise ValueError("Invalid DNA String. Must only contain A C G T")

        super().__init__(NAString.upper())

    # Overwriting function
    def VerifyNucleotide(self, NAString):
        return False if re.match(self.DNA_REGEX, NAString) == None else True

    # Find the other half of the DNA strand (the other helix)
    def ReverseCompliment(self):
        compliment = ""
        for nucleotide in self.NAString:
            compliment += self.NUCLEOTIDE_COMPLIMENTS[nucleotide]
        return compliment[::-1]
