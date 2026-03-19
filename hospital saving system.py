# Hospital file saving system
Patients = []
while True :
    print("1. Add a patient")
    print("2. View existing patient's Data")
    print("3. Close")
    options = input("What would you like to do today? ")
    if options == "1":
        Name = input("What is the patient's name? ")
        Weight = int(input("What is " + Name +"'s Weight in KG? "))
        Height = float(input("What is " + Name +"'s Height? "))
        index = Weight/(Height*2)
        patient = {
            "Name" : Name,
            "Weight" : Weight,
            "Height" : Height,
            "BMI" : index
            }
        Patients.append(patient)
        print("Patient saved.")
    elif options == "2":
        if not Patients:
            print("No Patients yet")
        else:
            print("\nPatient list:")
            for i, p in enumerate(Patients, 1):
                print(str(i) + ". " + p["Name"])
    elif options == "3":
        print("Have a good day.")
        break
    else:
        print("\n\nInvalid Option!")
            
            