# Multiple Payers Feature - Implementation Summary

## What Was Implemented

I've successfully added support for multiple payers per expense. This allows scenarios like:
- **Example**: Dinner costs $100. Alice pays $60, Bob pays $40. Both are payers, and the $100 is split among the group.

## Changes Made

### 1. Database Schema (`init_db.sql` + `migration_add_payments.sql`)
- Added `expense_payments` table to track multiple payers
- Each row stores: `expense_id`, `user_id`, `amount_paid`

### 2. Domain Model (`domain/expenses.py`)
- Added `payments: Dict[int, float]` attribute to `Expense` class
- Tracks {user_id: amount_paid} for multiple payers

### 3. Repository (`persistence/expense_repo.py`)
- Added `add_expense_payment()` method to persist payments
- Updated `list_expenses_by_group()` to load payments from database

### 4. Service (`services/expense_service.py`)
- Updated `add_expense()` to persist payments when present

### 5. Balance Calculation (`services/balance_service.py`)
- Updated `compute_balances()` to handle both:
  - **Multiple payers**: Each payer gets credit for (amount_paid - their_share)
  - **Single payer**: Backward compatible with existing logic

### 6. CLI (`interface/cli.py`)
- Updated `add_expense_cli()` to ask: "Single payer or multiple? (s/m)"
- **Single payer (s)**: Works as before
- **Multiple payers (m)**: Prompts for payer_id:amount pairs

## How to Use

### Step 1: Run the Migration
Apply the database migration to add the new table:

```bash
docker exec -it mysql mysql -u root -prootpassword expense_db < migration_add_payments.sql
```

Or manually inside MySQL:
```bash
docker exec -it mysql mysql -u root -prootpassword
USE expense_db;
CREATE TABLE IF NOT EXISTS expense_payments (
    expense_id INT,
    user_id INT,
    amount_paid DECIMAL(10, 2) NOT NULL,
    PRIMARY KEY (expense_id, user_id),
    FOREIGN KEY (expense_id) REFERENCES expenses(expense_id),
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);
```

### Step 2: Test the Feature

#### Example: Multiple Payers
1. Start the app: `docker-compose run --rm app python main.py`
2. Select **Option 12** (Add Expense)
3. Enter:
   - Expense ID: `5001`
   - Group ID: `1`
   - Amount: `100`
   - Description: `Dinner`
   - **Single payer or multiple payers? (s/m):** `m`
   - **Enter payer_id:amount pairs:** `101:60,102:40`
   - Split strategy: `equal`
   - Member IDs: `101,102,103`

**Result**: 
- User 101 paid $60, owes $33.33 (their share), net: +$26.67
- User 102 paid $40, owes $33.33 (their share), net: +$6.67
- User 103 paid $0, owes $33.33 (their share), net: -$33.33

#### Example: Single Payer (Backward Compatible)
1. Select **Option 12** (Add Expense)
2. Enter:
   - Expense ID: `5002`
   - Group ID: `1`
   - Amount: `90`
   - Description: `Lunch`
   - **Single payer or multiple payers? (s/m):** `s`
   - **Paid by user ID:** `101`
   - Split strategy: `equal`
   - Member IDs: `101,102,103`

**Result**: Works exactly as before!

## Verification

- **View Balances (Option 13)**: Should correctly show net balances
- **View Settlements (Option 14)**: Should suggest optimal payments

## Backward Compatibility

✅ Existing single-payer expenses continue to work
✅ Old data is unaffected
✅ New `expense_payments` table is only used when multiple payers are specified
