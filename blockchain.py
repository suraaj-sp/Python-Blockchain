# The blockchain stores each transaction with a reference to the previous one.
blockchain = []


def get_last_blockchain_value():
    # Return the latest transaction in the chain.
    return blockchain[-1]


def add_value(transaction_amount, last_transaction=[1]):
    # Append a transaction containing the previous transaction and amount.
    blockchain.append([last_transaction, transaction_amount])


def get_user_input():
    # Convert the user's input from text to a floating-point number.
    user_input = float(input("Your transaction amount please: "))
    return user_input


if __name__ == '__main__':
    # Create the first transaction using the default previous transaction.
    tx_amount = get_user_input()
    add_value(tx_amount)

    # Add the second transaction and link it to the first.
    tx_amount = get_user_input()
    add_value(
        last_transaction=get_last_blockchain_value(),
        transaction_amount=tx_amount,
    )

    # Add the third transaction and link it to the latest one.
    tx_amount = get_user_input()
    add_value(tx_amount, get_last_blockchain_value())

    while True:
        tx_amount = get_user_input()
        add_value(tx_amount, get_last_blockchain_value())

        # Output the blockchain list to console.
        for block in blockchain:
            print("Outputting block...")
            print(block)
