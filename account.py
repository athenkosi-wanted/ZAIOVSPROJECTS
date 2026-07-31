"""Account management module for ATM system.

Provides functionality for:
- Account registration
- User authentication (login)
- Balance updates
- Account lookup
- Logging account-related events

Data is stored in a CSV file.
"""

import csv
import hashlib
import random
from datetime import datetime


class Account:
    """Account management module for ATM system.

Provides functionality for:
- Account registration
- User authentication (login)
- Balance updates
- Account lookup
- Logging account-related events

Data is stored in a CSV file for persistence.
"""

import csv
import hashlib
import random
from datetime import datetime


class Account:
    """
    Represents a bank account system.

    Handles:
    - Creating and storing accounts
    - Validating login credentials
    - Managing balances
    - Performing account lookups
    """

    FILE_NAME = "account.csv"

    def __init__(self):
        """Initialize Account system and ensure file exists."""
        self.create_file_if_not_exists()

    def create_file_if_not_exists(self):
        """Create account file with headers if it does not exist."""
        try:
            with open(self.FILE_NAME, "x", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(
                    ["account_number", "phone", "pin_hash", "balance"]
                )
        except FileExistsError:
            pass

    def hash_pin(self, pin):
        """
        Hash a PIN using SHA-256 for secure storage.
        Parameters:
        - pin (str): The plain-text PIN entered by the user
        Returns:
        - str: A hexadecimal hash of the PIN
        """
         # SHA-256 is chosen because it is secure and widely used.
        return hashlib.sha256(pin.encode()).hexdigest()
    
    def generate_account_number(self):
        """
        Generate a unique 8-digit account number. 
        Ensures that the generated number does not already exist
        in the account file.
        """
        existing_number = set()

        with open(self.FILE_NAME, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                existing_number.add(row["account_number"])

        while True:
            number = str(random.randint(10000000, 99999999))
            if number not in existing_number:
                return number        


    def register(self, phone, pin):
        """
        Register a new account
        - Validates that the phone number does not already exist
        - Generates a unique account number
        - Hashes the PIN for secure storage
        - Stores the new account in the CSV file
        - Logs the registration event
        """
        phone = phone.strip()

        # double-check to prevent duplicates
        if self.phone_exists(phone):
            return None

        account_number = self.generate_account_number()
        pin_hash = self.hash_pin(pin)

        with open(self.FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([account_number, phone, pin_hash, 0.0])

        self.log_event(phone, "REGISTERED")

        return account_number


    def phone_exists(self, phone):
        """
        Check whether a phone number is already registered.

        Parameters:
        phone (str): Phone number to check

        Returns:
        bool: True if the phone exists, False otherwise.
        """

        phone = phone.strip()
        with open(self.FILE_NAME, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row["phone"].strip() == phone:
                    return True
        return False

    def login(self, phone, pin):
        """
        Validate user login credentials
        
        Compares the provided phone number and hashed PIN
        against stored account data.

        Parameters:
        User's phone number
        User's PIN

        Returns:
        User account data if login is successful
        None, If credentials are invalid.
        """
        
        phone = phone.strip()
        pin_hash = self.hash_pin(pin)

        with open(self.FILE_NAME, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row["phone"].strip() == phone and row["pin_hash"] == pin_hash:
                    self.log_event(phone, "LOGIN_SUCCESS")
                    return row

        self.log_event(phone, "LOGIN_FAILED")
        return None


    def update_balance(self, phone, new_balance):
        """
        Update the balance of a specific account.

        Uses a read-modify-write approach:
        - Reads all records
        - Updates the matching account
        - Writes all records back to the file.
        """
        rows = []  

        with open(self.FILE_NAME, "r") as file:
            reader = csv.DictReader(file)
            rows = list(reader)

        for row in rows:
            if row["phone"] == phone:
                row["balance"] = str(new_balance)

        with open(self.FILE_NAME, "w", newline="") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["account_number", "phone","pin_hash","balance"]
            ) 
            writer.writeheader()
            writer.writerows(rows)

    def log_event(self, phone, event):
        """
        Log an account-related event with a timestamp.
        Events include:
        - REGISTERED
        - LOGIN_SUCCESS
        - LOGIN_FAILED.
        """

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open('log.csv', "a") as file:
            file.write(f"{timestamp},{phone},{event}\n") 

    def get_account_by_number(self, account_number):
        """Return account row by account number."""
        with open(self.FILE_NAME, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row["account_number"] == account_number:
                    return row
            return None
            
    def update_two_accounts(self, sender_phone, receiver_account, amount):
        """
        Update balances for both sender and receiver.
        Deduct from sender and add to receiver.
        """
        rows = []
        
        with open(self.FILE_NAME, "r") as file:
            reader = csv.DictReader(file)
            rows = list(reader)

        for row in rows:
            # Deduct from sender
            if row["phone"] == sender_phone:
                row["balance"] = str(float(row["balance"]) - amount)

            # add to receiver
            if row["account_number"] == receiver_account:
                row["balance"] = str(float(row["balance"]) + amount)

        with open(self.FILE_NAME, "w", newline="") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["account_number", "phone", "pin_hash", "balance"]

            )
            writer.writeheader()
            writer.writerows(rows)        

            

   

   


           





