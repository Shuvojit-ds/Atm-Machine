# ATM Machine Management System

## Project Overview

The ATM Machine Management System is a Python-based project developed as part of a university semester project. It uses Object-Oriented Programming (OOP) concepts to simulate basic ATM operations.

The system allows users to create and manage their PIN, check their account balance, and withdraw money through a simple menu-driven interface.

## Objectives

- To understand and implement Object-Oriented Programming concepts.
- To develop a simple ATM simulation using Python.
- To understand the use of classes, objects, methods, and constructors.
- To implement basic banking operations using conditional statements and loops.

## Technologies Used

- **Programming Language:** Python
- **Concepts:** Object-Oriented Programming (OOP)
- **IDE:** Visual Studio Code
- **Version Control:** Git and GitHub

## Features

1. **PIN Creation:** Users can create an ATM PIN and set an initial balance.
2. **PIN Management:** Users can change their existing PIN.
3. **Balance Inquiry:** Users can check their available balance after PIN verification.
4. **Cash Withdrawal:** Users can withdraw money if sufficient balance is available.
5. **Input Validation:** Checks whether the withdrawal amount is valid.
6. **Menu-Driven Interface:** Provides different ATM operations through a simple menu.

## Project Structure

```text
Atm-Machine/
│
├── AtmMachine.py
├── README.md
└── screenshots/
```

## Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/Shuvojit-ds/Atm-Machine.git
```

### Step 2: Open the Project Folder

```bash
cd Atm-Machine
```

### Step 3: Run the Python File

```bash
python AtmMachine.py
```

## Output

### 1. Main Menu

```text
Hi, How can I help you?

1. Create PIN
2. Change PIN
3. Check Balance
4. Withdraw Balance
5. Exit

Enter your choice:
```

### 2. PIN Creation

```text
Provide your PIN: 1234
Provide your balance: 5000

PIN created successfully!
```

### 3. PIN Changing

```text
Are you forget your PIN? (Yes/No): No
Provide your old PIN: 1234
Provide your new PIN: 5678

PIN changed successfully!
```

### 4. Balance Inquiry

```text
Enter your PIN: 5678

Your balance: 5000
```

### 5. Cash Withdrawal

```text
Enter your PIN: 5678
Enter withdraw amount: 2000

Withdraw successful!
Remaining balance: 3000
```

*Note: The outputs above are sample outputs illustrating the intended features.*

## OOP Concepts Implemented

| OOP Concept | Implementation |
|---|---|
| Class | AtmMachine |
| Object | atm |
| Constructor | __init__() |
| Encapsulation | PIN and balance stored as instance attributes |
| Methods | create_pin(), change_pin(), check_balance(), withdraw_balance() |

## Learning Outcomes

- Learned how to create classes and objects in Python.
- Understood the role of constructors and the `self` keyword.
- Practiced conditional statements and loops.
- Learned how to create and call methods.
- Applied OOP concepts in a practical project.

## Future Improvements

- Add deposit functionality.
- Add transaction history.
- Add PIN verification with a limited number of attempts.
- Store account information in a database.
- Develop a graphical user interface (GUI).

## Disclaimer

This project is developed for educational purposes only. It is a basic ATM simulation and is not intended for real banking transactions.

## Author

**Shuvojit Shil**

B.Tech – Computer Science and Engineering (AI & ML)

GitHub: https://github.com/Shuvojit-ds

LinkedIn: https://www.linkedin.com/in/shuvojit-shil-ds/

---

**University Semester Project | Python | Object-Oriented Programming**
