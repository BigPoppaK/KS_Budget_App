from datetime import datetime

CATEGORIES = {"I": "Income", "E": "Expense"}
## To format datetime correctly we must contain the format in a string object because the 'strftime' and 'strptime' methods will not work with a string literal.
dateFormat = "%d-%m-%Y"

def getDate(prompt, allow_default = False):
    dateString = input(prompt)
    if allow_default and not dateString:
        return datetime.today().strftime(dateFormat)
    
    try:
        validDate = datetime.strptime(dateString, dateFormat)
        return validDate.strftime(dateFormat)
    except ValueError:
        print("Invalid format. Enter in dd-mm-yyyy format")
        return getDate(prompt, allow_default)

def getAmount():
    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")
        return amount
    except ValueError as e:
        print(e)
        return getAmount()

def getCategory():
    category = input("Enter category for transaction (Income (I) or Expense (E)): ").upper()
    if category in CATEGORIES:
        return CATEGORIES[category]
    
    print("User must input correct category option. Input 'I' for Income or 'E' for Expense")
    return getCategory()

def getDescription():
    return input("Enter description for transaction: ")

