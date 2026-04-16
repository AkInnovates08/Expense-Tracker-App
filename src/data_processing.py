import pandas as pd

def load_and_clean_data(filepath):
    # Load dataset
    df = pd.read_csv(filepath)

    # Clean column names
    df.columns = df.columns.str.strip()

    # Convert Date
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

    # Convert Amount
    if 'Amount' in df.columns:
        df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')

    # Drop missing values
    df.dropna(inplace=True)

    # Feature Engineering
    if 'Date' in df.columns:
        df['Month'] = df['Date'].dt.to_period('M')
        df['Day'] = df['Date'].dt.day_name()

    return df


def get_summary(df):
    total_expense = df['Amount'].sum()
    total_transactions = len(df)

    return total_expense, total_transactions


def category_analysis(df):
    return df.groupby('Category')['Amount'].sum().sort_values(ascending=False)


def monthly_analysis(df):
    return df.groupby('Month')['Amount'].sum()


def payment_analysis(df):
    if 'Payment Method' in df.columns:
        return df.groupby('Payment Method')['Amount'].sum()
    return None

def generate_insights(df):
    insights = []

    # Highest spending category
    top_category = df.groupby('Category')['Amount'].sum().idxmax()
    insights.append(f"Highest spending category is {top_category}")

    # Monthly peak
    peak_month = df.groupby('Month')['Amount'].sum().idxmax()
    insights.append(f"Highest spending month is {peak_month}")

    # Average spending
    avg = df['Amount'].mean()
    insights.append(f"Average transaction amount is ₹{avg:.2f}")

    return insights