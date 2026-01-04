import pandas as pd

df = pd.read_csv("sales_data.csv")
print(df.head())

# Data Cleaning
df.dropna(inplace=True)              # Remove missing values
df['date'] = pd.to_datetime(df['date'])  # Convert date column



# STEP 6: Data Validation
if df.empty:
    raise ValueError("Dataset is empty after cleaning")


# STEP 7: Data Exploration
print(df.info())
print(df.describe())
print(df['product_category'].value_counts())




# STEP 8.1: Sales by Category
sales_by_category = df.groupby('product_category')['sales_amount'].sum()
print(sales_by_category)




# STEP 8.2: Monthly Sales Trend
df['month'] = df['date'].dt.month
monthly_sales = df.groupby('month')['sales_amount'].sum()
print(monthly_sales)



#bar chart

import matplotlib.pyplot as plt

sales_by_category.plot(kind='bar')
plt.title('Sales by Product Category')
plt.xlabel('Product Category')
plt.ylabel('Total Sales ($)')
plt.tight_layout()
plt.savefig('visualizations/sales_by_category.png')
plt.show()




#line chart
monthly_sales.plot(kind='line', marker='o')
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Sales ($)')
plt.grid(True)
plt.tight_layout()
plt.savefig('visualizations/monthly_sales_trend.png')
plt.show()




#pie chart
sales_by_category.plot(kind='pie', autopct='%1.1f%%')
plt.title('Sales Distribution by Category')
plt.ylabel('')
plt.tight_layout()
plt.savefig('visualizations/sales_distribution.png')
plt.show()





# Testing
assert sales_by_category.sum() > 0
assert monthly_sales.shape[0] > 0

