patient_name = [
    {"Name": "Ali" , "age" : 21 , "disease" : "Fever"},
    {"Name": "Sana" , "age" : 24 , "disease" : "Flu"},
    {"Name": "Sania" , "age" : 53 , "disease" : "Brain tumor"}
]
menu = ("Add Patient","Show Patients" , "Search Patient", "Remove Patient" , "Exit")



def add_patient():
    name = input("Enter your Patient name: ")
  
    for patient in patient_name:
        if patient["Name"].lower() == name.lower():
            print("Error the patient name exits ")
            return 
            
    age = int(input("Enter your Patient age: "))
    disease = input("Enter your Patient disease: ")
    new_patient = {
        "Name" : name,
        "age" : age,
        "disease" : disease
    }
    patient_name.append(new_patient)
    print("Patient name added successfully.")

def show_patient():
    print("---Current Patient List---")
    for patient in patient_name:
        print(f"Name {patient['Name']} , age {patient['age']} , disease {patient['disease']}")
        

def search_patient():
    name = input("Enter name: ")
    found = False
    for patient in patient_name:
        if patient["Name"].lower() == name.lower(): 
            print(f"Yes! patient is in list.. Age: {patient['age']}, Disease: {patient['disease']}")
            found = True
            break
    if not found:
        print("No, patient is not in list")

def remove_patient():
    search_patient_name = input("Enter patient name to remove: ")
    for patient in patient_name:
        if patient["Name"] == search_patient_name:
            patient_name.remove(patient)
            print("Patient removed successfully.")
            return
    print("Patient not found.")


print("---CITY HOSPITAL---")
while True:
    print(f"\n1.{menu[0]}")
    print(f"2.{menu[1]}")
    print(f"3.{menu[2]}")
    print(f"4.{menu[3]}")
    print(f"5.{menu[4]}")
    
    choice = input("\nEnter your Choice: ")
    
    if choice == "1":
        add_patient() 

    elif choice == "2":
        show_patient() 
    
    elif choice == "3":
        search_patient()

    elif choice == "4":
        remove_patient()

    elif choice == "5":
        print("You are exited from program.")
        break 

    else:
        print("Invalid choice! Try again.")


    