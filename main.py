import pandas as pd
import csv
from datetime import datetime
from user_data import *

class CSV:
    CSV_FILE = "budget_data.csv"
    COLUMNS = ["date","amount","category","description"]
    dateFormat = "%d-%m-%Y"

    ## Tries to read in the data from an already established CSV file of the same name as CSV_FILE or creates a new datafile (CSV) for our project
    @classmethod
    def initialize(target):
        try:
            pd.read_csv(target.CSV_FILE)
        except FileNotFoundError:
            dataf = pd.DataFrame(columns=target.COLUMNS)
            dataf.to_csv(target.CSV_FILE, index=False)

    ## Adds new entries to our established csv file. 
    @classmethod
    def addEntry(target,date,amount,category,description):
        new_entry = {"date": date, "amount": amount, "category": category, "description": description}
        with open(target.CSV_FILE, "a",newline="") as csvfile:
            writer = csv.DictWriter(csvfile,fieldnames =target.COLUMNS)
            writer.writerow(new_entry)
        print("Entry added")

    @classmethod
    def getTransactions(target,strtDate,endDate):
        dataf = pd.read_csv(target.CSV_FILE)
        dataf["date"] = pd.to_datetime(dataf["date"], format=CSV.dateFormat) 
        strtDate = datetime.strptime(strtDate,CSV.dateFormat)
        endDate = datetime.strptime(endDate,CSV.dateFormat)

        ## We create a mask that reference checks across our dataframe in pandas. The mask is a bitwise filter (& vs and) that determines whether our value is within our set constraints. This ensures that the date data will be set to our chosen start and end date.
        mask = (dataf["date"] >= strtDate) & (dataf["date"] <= endDate)
        filteredData = dataf.loc[mask]

        if filteredData.empty:
            print("No transactions found.")
        else:
            print(f"Transactions from {strtDate.strftime(CSV.dateFormat)} to {endDate.strftime(CSV.dateFormat)}:\n")
            print(filteredData.to_string(index = False))

            totalIncome = filteredData[filteredData["category"] == "Income"]["amount"].sum()
            totalExpense = filteredData[filteredData["category"] == "Expense"]["amount"].sum()

            print("\nSummary:")
            print(f"Total Income: ${totalIncome:.2f}")
            print(f"Total Expenses: ${totalExpense:.2f}")
            print(f"Total Savings = ${totalIncome-totalExpense:.2f}")

        return filteredData


## main method function used to add a transaction to our data list. It implements the methods defined in user_data and stores each result in a variable. Then uses the stored results as paramters in the addEntry class method to make a new addition to our data CSV.
def add():
    CSV.initialize()
    date = getDate("Enter the date of the transaction [dd-mm-yyyy] or enter for the current date.: ",allow_default=True)
    amount = getAmount()
    category = getCategory()
    description = getDescription()
    CSV.addEntry(date,amount,category,description)

    
def main():
    while True:
        print("\n1. Add a new transaction")
        print("\n2. View transactions")
        print("\n3.Exit")
        choice = input()
        if choice == "1":
            add()
        elif choice == "2":
            print("Specify range for transactions: ")
            startDate = getDate("Start date (dd-mm-yyyy): ")
            endDate = getDate("End date (dd-mm-yyyy): ")
            dataf = CSV.getTransactions(startDate,endDate)
        elif choice == "3":
            print("Exiting.")
            break
        else:
            print("Select an option 1, 2, or 3.")

## Ensures that code will only run if the file is titled main. In other cases like if the file was to be imported to another area then the main function [our program] will not run.
if __name__ == "__main__":
    main()