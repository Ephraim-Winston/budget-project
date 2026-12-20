import csv 
from datetime import datetime
#why is the import syntax different for these two
#Initialize transactions list

FILENAME = "transactions.csv"



class Transaction:
    #The __init__ method initializes the attributes (variables) of an object when a class instance is created.
    def __init__(self, date, description, amount):
        self.date = date
        self.description = description
        self.amount= float(amount)

    def display(self):
        #Display a formatted string of the transaction
        #What is difference between formatted and unformatted
        return f"Date:{self.date}, Description: {self.description}, Amount: {self.amount}"



#maybe change name to RemoveTransaction later. *Consider removing this comment*



class Budget:
    def __init__(self):
        #initialize with an empty list of transactions
        self.transactions=[] 

    def add_transaction(self, date, description,amount):
        #Transaction(self, date, description, amount) This is calling an instance of the Transaction class inside of the budget class method.
        new_transaction = Transaction(date, description, amount)
        self.transactions.append(new_transaction)
    
    def input_transaction_loop(self, filename = FILENAME):

        input_transaction_confirm= input("would you like to add a transaction?(y/n)").lower()

        while True:
            if input_transaction_confirm == 'n':
                break
            if input_transaction_confirm == 'y':
            # i want to replace the above code with a menu
            #NECCESSARY menu options?: add transaction, remove transaction (which branches into remove by datetime, and remove by description)
           
                date = input("Enter date (MM-DD-YYYY): ") #I want to make it so that this applies the proper formatting automatically regardless of user attempts/mistakes.
                #Already had an error with above code it allowed me to put in 2026-18-2026 which means it is accepting year values for the day. There needs to be character limits and number specificity.
                description = input("Enter description: ") #input prompt needs more specificity. What description? 
                amount = float(input("Enter amount:$ "))
                self.add_transaction(date, description, amount)
                self.save_to_csv(filename)

            if input("Add another? (y/n): ").lower() != 'y':
                break

    def remove_transaction(self, index):
        #function takes in an index as it's argument
        if 0<= index < len(self.transactions):
            #ensured that the index is within the range of the self.transaction array
            del self.transactions[index]
            #after taking in a number/index as an argument delete the transaction at the provided index inside of self.transactions

    def remove_all_transactions(self,filename):
        self.transactions.clear()
        self.save_to_csv(filename)

    def calculate_balance(self):
        #function does not take in any arguments...interesting. other than self which "isn't a parameter".
        return sum([transaction.amount for transaction in self.transactions])
        #Above is a list commprehension. Inside of an array [] we have a for loop iterating through self.transactions, which is an array of transaction objects created by Transaction.
        #Iterating through each transaction the loop will extract transaction.amount accesing the amount values and placing each value into our array return sum([amount, amount,amount ])
    
    def display_transactions(self):
        for transaction in self.transactions:
            print(transaction.display())
    def save_to_csv(self, filename):
        #takes in a filename as a parameter...maybe i should restrict rile types here.
        with open(filename, 'w', newline= '') as file:
            #takes in file name as a write file and stores it in the "file" variable i think newline='' makes sure to not have any extra blank lines in between files
            writer = csv.writer(file)
            #i think attatching a writer object to file
            writer.writerow(['Date','Description','Amount'])
            #so that here we can access the writer object and use it's writerow method to create a header for our columns of date description and amount 
            for transaction in self.transactions:
                #loop through transactions in our budgets objects self.transactions = [] attribute and for each transactions write in a row the values of the transactions date, description, and amount 
                writer.writerow([transaction.date,transaction.description, transaction.amount])
    #FUNCTIONALITY TO ADD: this funcntion needs to check if data exists in csv how to check if csv has data?
    def load_from_csv(self, filename):
        try:
            with open(filename, 'r') as file:
                reader = csv.reader(file)
                next(reader)
                #The built-in next() function in Python is used to retrieve the next item from an iterator. 
                for row in reader:
                    date = row[0]
                    description = row[1]
                    amount = float(row[2])
                    self.add_transaction(date,description,amount)
        except FileNotFoundError:
            print(f"Error: {filename} not found.")



class RemoveData:
    def __init__(self, budget, filename):
        self.budget = budget
        self.filename = filename

    #def remove_all_transactions(self, budget):


    def remove_by_description(self):
        description = input("Enter transaction description: ")
        
        matches = [t for t in self.budget.transactions if t.description.lower()==description.lower()]
        #this is a list comprehension 
        #for every transaction in the budget objects transactions array, if the lowercase description of that transaction matches the lowercase description provided by user input then place the transaction into the matches array.
        if not matches:
            print("No matches found.")
            return

        print("Matches found")
        for t in matches:
            print(t.display())
        #displays the matching transactions in the terminal    
        #for now display creates a formatted string, i'd like to make it so it displays a drop down of potential matches the user can select from
#How to turn inputs into buttons?
#why isn't this input stored in a variable...when does it show up to user?
        #delete_all_matches = input("Delete all? (y/n)?: ")
        if input("Delete all? (y/n)?: ").lower()== "y":
            self.budget.transactions = [t for t in self.budget.transactions if t.description.lower()!= description.lower()]
            self._resave()
            #_resave() is a developer defined method defined later in the RemoveData object.

            print("Deleted")

    def remove_by_datetime(self):
        date = input("Enter date (YYYY-MM-DD): ")
        matches = [t for t in self.budget.transactions if t.date == date]

        if not matches:
            print("No matches found.")
            return
        print("Matches founds.")
        for t in matches:
            print(t.display())
    
        if input("Delete all? (y/n)").lower( )== "y":
            self.budget. transactions = [t for t in self.budget.transactions if t.date != date]
            self._resave()

            print("Deleted.")
        #add matching and confirmation logic here
        #same structure as above
        #where is filename passed from?
    def _resave(self):
        with open(self.filename, 'w', newline = "") as file:
            writer = csv.writer(file)
            writer.writerow(['Date', 'Description', 'Amount'])
            for t in self.budget.transactions:
                writer.writerow([t.date, t.description, t.amount])
# Example usage


if __name__ == "__main__":
    my_budget = Budget()
    my_budget.load_from_csv(FILENAME)
    #my_budget.remove_transaction (0)
    my_budget.save_to_csv(FILENAME)
    my_budget.display_transactions()
    my_budget.input_transaction_loop()
    #need a button to flip transaction loop from true to false that will be my add transaction button eventually


#if my_budget.transactions == False:


    
   


'''''
my_budget = Budget()
my_budget.add_transaction("2025-01-14", "Grocery shopping", -50.0)
my_budget.add_transaction("2025-01-15", "Salary", 1000.0)

my_budget.display_transactions()  # Show all transactions
print(f"Balance: {my_budget.calculate_balance()}")  # Show current balance

# Save and load transactions
my_budget.save_to_csv("transactions.csv")
my_budget.load_from_csv("transactions.csv")
'''