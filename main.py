#context manager
import json

def add_file(file):
    pass

def find_file(file):
    pass

def save():
    pass


def delete():
    pass


def find():
    pass

#here is the main block
def run(inp): 
    if inp == "del":
        delete()
    elif inp == "save":
        save()
    elif inp == "find":
        find()
    else:
        print("please write a good choice")
        return run()
run(input("what you want to do: Find_contacts/save_contacts/del_contacts write: find/save/del").lower())