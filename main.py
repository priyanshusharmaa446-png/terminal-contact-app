#context manager
import json
with open("contacts.json" , "r") as contacts:
        contact = json.load(contacts)
def add_file(file):
    pass

def find(name, ask_to_create=True):
  for entry in contact:
    if name in entry:
      print(entry[name])
      return True

  if ask_to_create:
    print("This contact doesn't exist.")
    if input("Do you want to create a contact? Type yes/no: ").lower() == "yes":
      new_name = input("Please name your contact: ")
      new_num = int(input("Please write the contact number: "))
      save(new_name, new_num)
  return False


def save(name, number):
  if find(name, ask_to_create=False):  
    print("You already have a contact with this name.")
    return

  contact.append({name: number})
  with open("contacts.json", "w") as contacts:
    json.dump(contact, contacts, indent=4)
  print("saved")



def delete(name):
    if not find(name):
       print("you dont have a contact named this ")
       return 
    for names in contact:
       if name in names:
          contact.remove(names)
       with open("contacts.json", "w") as contacts:
          json.dump(contact,contacts,indent=4)

       return "saved"

#here is the main block
def run(inp): 
    if inp == "del":
        delete(input("what contact you want to delete: "))
    elif inp == "save":
        save(input("Please name your contact:- "), int(input("please write the contact related:- ")))
    elif inp == "find":
        find(input("please type a name: "))
    else:
        print("please write a good choice")
        return run()
while True:
    inp = input("want to start yes/no: ").lower()
    if inp == "yes":
        run(input("what you want to do: Find_contacts/save_contacts/del_contacts write: find/save/del:- ").lower())
    else:
       break