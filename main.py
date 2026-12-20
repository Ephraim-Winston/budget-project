from fastapi import FastAPI
from pydantic import BaseModel
#importing my budget class and FILENAME variable from my base budget_tracker file.
from budget_tracker import Budget, FILENAME
from fastapi.middleware.cors import CORSMiddleware

#initializing fastAPI
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
#cREATE A bUDGET INSTANCE AND LOAD EXISTING TRANSACTIONS FROM csv
my_budget = Budget()
my_budget.load_from_csv(FILENAME)

# Define the structure of transaction data received from the frontend
class TransactionInput(BaseModel):
    date : str
    description : str
    amount : float

@app.get("/")
def read_root():
    return {"Hello":"World"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id" : item_id, "q" : q}

# NEW ENDPOINT: Add a transaction
# Receives transaction information from the frontend as JSON

#Add transaction though post
@app.post("/transactions")
def add_transaction(transaction : TransactionInput): #

    my_budget.add_transaction(
        transaction.date,
        transaction.description,
        transaction.amount

    )
    my_budget.save_to_csv(FILENAME)
    return {"message" : "Transaction added successfully"}

# NEW ENDPOINT: Retrieve all transactions

# NEW ENDPOINT: Remove all transactions

@app.delete("/transactions")
def delete_all_transactions():
    my_budget.remove_all_transactions(FILENAME)
    return {"message": "All transactions deleted"}

#retrieve transaction through get 

@app.get("/transactions")
def get_transactions():

    #return transaction information as a JSON list....why are we returning an array?
    return [
        {
            "date" : t.date,
            "description" : t.description,
            "amount" : t.amount
        }
        for t in my_budget.transactions
    ]


# NEW ENDPOINT: Retrieve current balance
@app.get("/balance")
def get_balance():
    return {"balance" : my_budget.calculate_balance()}