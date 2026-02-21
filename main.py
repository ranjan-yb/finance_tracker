# print("Welcome to the Finance Tracker application!")
from src.processor import clean_transaction_data, calculate_total_spending
from src.visualizer import plot_spending_by_category


def main():
    print("__ Financial Tracker Starting __")
    raw_data_file = './data/raw_spending.csv'
    cleaned_df =  clean_transaction_data(raw_data_file)

    print("\nSuccessfully processed data:")
    print(cleaned_df)
    
    cleaned_df.to_csv('data/processed_spending.csv', index=False)
    print("\nFile saved to data/processed_spending.csv")



# Function to calculate total spending
def show_total_spending():
    cleaned_data = './data/processed_spending.csv'
    total = calculate_total_spending(cleaned_data)
    print(f"\nTotal Spending: ${total:.2f}")


# Function to generate and show the spending by category chart
def show_spending_chart():
    df= './data/processed_spending.csv'
    plot_spending_by_category(df)


if __name__ == "__main__":
    main()
    show_total_spending()
    show_spending_chart()

