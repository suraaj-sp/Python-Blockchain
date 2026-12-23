# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

blockchain = []

def get_last_blockchain_value():
    return blockchain[-1]

def add_value(transaction_amount, last_transaction=[1]):
    # Use a breakpoint in the code line below to debug your script.
    blockchain.append([last_transaction,transaction_amount])  # Press Ctrl+F8 to toggle the breakpoint.

print(transaction_amount)

def get_user_input():
    return float(input("Your transaction amount please: "))

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    tx_amount = get_user_input()
    add_value(tx_amount)
    tx_amount = get_user_input()
    add_value(last_transaction=get_last_blockchain_value(), transaction_amount=tx_amount)
    tx_amount = get_user_input()
    add_value(tx_amount, get_last_blockchain_value())

print(blockchain)
# See PyCharm help at https://www.jetbrains.com/help/pycharm/
