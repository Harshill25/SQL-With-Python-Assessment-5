# SQL With Python — Assessment 5

This example uses Python's built-in `sqlite3` module to create users and orders,
enforce table constraints and a foreign key, add an email index, and query a
user order summary view.

## Run

From this directory, run:

```powershell
py main.py
```

The script creates `company_db.db` and sample rows on the first run. It keeps
existing rows on later runs. The sample passwords are placeholders for this
SQL exercise, not production credentials.

## Database objects

- `users`: primary key on `user_id`, unique non-null `email`, and non-null `password`
- `orders`: `user_id` foreign key referencing `users(user_id)`
- `idx_users_email`: index on `users.email`
- `user_order_summary`: each user's order count and total order amount

The example order columns are `order_id`, `user_id`, `product_name`, `amount`,
and `order_date`.
