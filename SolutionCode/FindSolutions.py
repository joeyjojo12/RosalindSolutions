#!/usr/bin/env python3

"""
This script takes the problem name and the dataset as inputs and returns the solution.
"""

import sys
import string

from Problems import *

def PrintUsage():
    print("Incorrect format. Usage: FindSolution.py <Problem Name> <Dataset>")

"""
This returns a title format for the string. The title() function
does not work because it changes all other letters in a string to
lower case. So DNA becomes Dna.
"""
def ToTitle(myString):
    result = ""
    allStrings = myString.split()

    for word in allStrings:
        result += word[0].upper() + word[1:]
    
    return result

"""
The 'main' function
"""
if len(sys.argv) != 3:
    PrintUsage()
else:
    className = ToTitle(sys.argv[1]).replace(" ","") # Change to title format and remove spaces
    dataset = sys.argv[2]
    
    try:
        #Get the class name and instance. This should be of a Problem class type.
        myclass = globals()[className]
        myclassinstance = myclass()
        if not isinstance(myclassinstance, Problem.Problem):
           raise TypeError("Invalid question type") 

        # Return the solution
        print(myclassinstance.FindSolution(dataset)) #TODO Should this return instead of print

    except Exception as inst:
        print("Error occurred:")
        print(inst.args[0])
