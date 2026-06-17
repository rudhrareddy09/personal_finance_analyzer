import pandas as pd
import numpy as np
import random 
from datetime import datetime, timedelta

def generate_transaction(n = 2000):
    np.random.seed(42)

    categories = {
        'Groceries': (30,50),
        'Rent': (1200, 1800),
        'Dining': (10, 80),
        'Entertainment': (5,60),
        'Utilities': (50, 200),
        'Transportation': (10, 75),
        'Shopping': (20, 300),
        'Healthcare': (15, 250),
        'Subscriptions': (5, 30),
        'Income': (2500, 5000)
    }

    start_date = datetime(2024, 1, 1)
    transactions = []

    for i in range(n):
        category = random.choice(list(categories.keys()))
        low, high = categories[category]
        amount = round(np.random.uniform(low,high), 2)

        if category == 'Income':
            amount = abs(amount)
        else:
            amount = -abs(amount)

        date = start_date + timedelta(days=random.randint(0, 545))

        transactions.append({
            'date': date.strftime('%Y-%m-%d'),
            'description': f"{category} transaction #{i}",
            'amount': amount, 
            'category': category
        })

    df = pd.DataFrame(transactions)
    df = df.sort_values('date').reset_index(drop=True)
    df.to_csv('data/transactions.csv', index=False)
    print(f"Generated {len(df)} transactions")
    print(df.head(10))
    print(f"\nCategory distribution:")
    print(df['category'].value_counts())
    return df

if __name__ == "__main__":
    generate_transaction()