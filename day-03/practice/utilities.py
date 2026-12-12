import json

"""_summary_
    Packages: 
    are python functions that can be called/imported in some other code/file. 
"""
def read_file(filename):
    with open (filename, "r") as file:
        return file.readlines()

def write_file(filename, json_object):
    with open (filename, "w+") as file:
        json.dump(json_object)

