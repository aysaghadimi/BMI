# --------------------------
#   BMI Management System 
# --------------------------

names = []
weights = []
heights = []
bmis = []
statuses = []


def help():
        print("\nOptions")
        print("1 or add: Add new user")
        print("2 or display: Show all users")
        print("3 or edit: Update user blood pressure and blood sugar")
        print("4 or delete: delete user's information")
        print("5 or search1: search by user's name")
        print("6 or search2: search by subname")
        print("7 or exit: Exit\n")


def get_data():
        print("\n--- Add New Person ---")
        name = input("enter your name: ")
        if name in names:
            print("this name is already exist!!!")
            return -1
        
        weight =float(input("enter your weight: "))
        height = float(input("enter your height: "))
        return name , weight, height

def calculate_status(bmi):
     if bmi < 18.5:
            status = "underweight!!!"
     elif bmi < 25:
            status = "normal"
     elif bmi < 30 :
            status = "overweight!!!"
     else:
            status = "obse"
     return status

def add(name,weight,height):
        names.append(name)    
        heights.append(height)  
        weights.append(weight)
        bmi = weight / (height**2)
        bmi = round(bmi,2)
        status = calculate_status(bmi)
        statuses.append(status)
        bmis.append(bmi)
def display(): 
          print("\n--- All Records ---")
          if len(names) == 0:
                print("no users yet!")
          
          for i in range(len(names)):
                print(f"{i+1}| {names[i]}| H: {heights[i]} | W: {weights[i]} | BMI: {bmis[i]} | Status: {statuses[i]}")
          print()
     

def edit(name,new_weight):
            print("\n--- Edit Person's info ---")
            i = names.index(name)
            weights[i] = new_weight
            new_bmi = new_weight / (height**2)
            new_bmi = round(new_bmi,2)
            bmis[i] = new_bmi
            status= calculate_status(new_bmi)
            statuses[i] = status
            print(f"updated {name}'s data")
      
def remove(name):
           print("\n--- Delete Person's info ---")
           i = names.index(name)
           del names[i]
           del weights[i]
           del heights[i]
           del bmis[i]
           del statuses[i]
           print(f"{name}'s information deleted")

def search1(name):
          print("\n--- Search (Exact Match) ---")
          if name in names:
                i = names.index(name)
                print(f"{names[i]}| H: {heights[i]} | W: {weights[i]} | BMI: {bmis[i]} | Status: {statuses[i]}")
                 
          else:
                print("user not found!")

def search2(sub_name):
        print("\n--- Search (Partial Match) ---")
        not_found = True
        for i,name in enumerate(names):
              if sub_name in name:
                    print(f"{names[i]}| H: {heights[i]} | W: {weights[i]} | BMI: {bmis[i]} | Status: {statuses[i]}")
                    not_found = False

        if not_found:
                    print("user not found!")
      


while True:
    choice = input("choose an optiant (1-7) or help: ").capitalize()
    if choice == "Help":
        help()

    elif choice == "1" or choice=="add":
            result = get_data()
            if result != -1:
                name , weight , height = result
                add(name,weight,height)
                  
           
    elif choice == "2" or choice=="display":
          display()
        
    elif choice == "3" or choice =="edit":
        name = input("enter your name: ")
        if name in names:
              new_weight = float(input("enter your new weight: "))
              edit(name,new_weight)
        else:
              print("user not found!")

    elif choice == "4" or choice =="delete":
        name = input("enter your name: ")
        if name in names:
          remove(name)
        else:
              print("user not found!")

    elif choice == "5" or choice =="search1":
          name = input("enter your name: ")
          search1(name)

    elif choice == "6" or choice =="search2":
        sub_name = input("enter your name: ")
        search2(sub_name)

    elif choice == "7" or choice =="exit":
        break
    else:
        print(f"{choice} not found!")

