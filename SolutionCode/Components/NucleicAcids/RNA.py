# RNA Class. This is a subclass of the NucleicAcid and inherits several methods.
# An RNA Object can be converted to a Protein object using the TranslateToProtein method.
# Various string methods are implemented in this class for ease of use by certain problems, 
# but they're mostly simple modifications.
# No complex algorithms should be implemented in this class or module.

import re

from Components.NucleicAcids.NucleicAcid import NucleicAcid

class RNA(NucleicAcid):

    RNA_NUCLEOTIDES         = "ACGU"
    RNA_REGEX               = '^[' + RNA_NUCLEOTIDES + ']+$'
    NUCLEOTIDE_COMPLIMENTS  = {'A':'U', 'C':'G', 'G':'C', 'U':'A'}

    def __init__(self, NAString):

        """
        If Thymine is present, replace with Uracil. This occurs if a DNA string is
        given. This will automatically transcribe the DNA string to RNA.
        """
        RNAString = NAString.upper().replace('T', 'U');

        # Make sure RNA string is valid
        if(self.VerifyNucleotide(RNAString) == False):
            raise ValueError("Invalid RNA String. Must only contain A C G U")

        super().__init__(RNAString)

    # Overwriting function
    def VerifyNucleotide(self, NAString):
        return False if re.match(self.RNA_REGEX, NAString) == None else True
