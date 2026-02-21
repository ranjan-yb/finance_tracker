# Code for generating charts
import pandas as p
import matplotlib.pyplot as plt



def plot_spending_by_category(file_path):
    df = p.read_csv(file_path)
    df.plot(kind='bar', x='category', y='amount', )
    plt.title('Spending by Category')
    plt.xlabel('category')
    plt.ylabel('amount ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('reports/spending_chart.png')
    print("Chart saved to reports/spending_chart.png")
    # plt.show()
    return 'reports/spending_chart.png'