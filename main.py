# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

blockchain = [[1]]

def get_last_blockchain_value():
    return blockchain[-1]

def add_value(transaction_value):
    # Use a breakpoint in the code line below to debug your script.
    blockchain.append([get_last_blockchain_value(),transaction_value])  # Press Ctrl+F8 to toggle the breakpoint.

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    add_value(3)
    add_value(4.5)
    add_value(9.65)

print(blockchain)
# See PyCharm help at https://www.jetbrains.com/help/pycharm/
