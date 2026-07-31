"""Transaction module for ATM system.

Handles all financial transactions including:
- Deposits
- Withdrawals
- EFT transfers
- Generating account statements

All transaction data is stored in a CSV file.
"""

import csv
from datetime import datetime


class Transaction:
    """
    Manages transaction-related operations.

    Responsible for:
    - Recording transactions
    - Storing transaction history
    - Retrieving statements for users
    """

    FILE_NAME = "transaction.csv"

    def __init__(self):
        """
        Initialize the Transaction system.

        Ensures that the transaction CSV file exists.
        If the file does not exist, it is created.
        """

        try:
            with open(self.FILE_NAME, "x", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(
                    ["timestamp", "phone", "type", "amount", "balance"]
                )

        except FileExistsError:
            #File already excists, no action needed.
            pass


    def record(self, phone, t_type, amount, balance):
        """
        Record a new transaction.

        This method:
        - Captures the current timestamp
        - Stores transaction details in the CSV file
        """

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(self.FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([timestamp, phone, t_type, amount, balance])
   
    def get_statement(self, phone):
        """
        Retrieve all transactions for a specific user.

        This method:
        - Reads the transaction file
        - Filters records by the given phone number
        - Returns all matching transactions

        If no transactions are found, an empty list is returned.
        """
        records = []

        with open(self.FILE_NAME, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row["phone"].strip() == phone.strip():
                    records.append(row)
                    
        return records
                        


