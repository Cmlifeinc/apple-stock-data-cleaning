import pandas as pd

apple_master = pd.read_csv('/Users/nicklove/Desktop/apple_sales_data/sales_data/archive (1)/aapl_master_enriched.csv')
apple_quarterly = pd.read_csv('/Users/nicklove/Desktop/apple_sales_data/sales_data/archive (1)/aapl_quarterly_master.csv')
apple_summary = pd.read_csv('/Users/nicklove/Desktop/apple_sales_data/sales_data/archive (1)/aapl_quarterly_summary.csv')
apple_stock = pd.read_csv('/Users/nicklove/Desktop/apple_sales_data/sales_data/archive (1)/aapl_stock_ml_features.csv')

print(apple_master.head())

for name, df in {
    "master": apple_master,
    "quarterly": apple_quarterly,
    "summary": apple_summary,
    "stock": apple_stock
}.items():
    print(f"\n--- {name.upper()} ---")
    print("shape:", df.shape)
    print("columns:", df.columns.tolist())
    print("\ndtypes:\n", df.dtypes)

print("master columns:", apple_master.columns)
print("stock columns:", apple_stock.columns)

print(apple_master.select_dtypes(include='object').columns
)

apple_master['date'] = pd.to_datetime(apple_master['date'])


print(apple_master.isnull().sum().sort_values(ascending=False).head(10)
)
print(apple_master.loc[
    (apple_master['date'] >= '2017-10-02') &
    (apple_master['revenue_total'].isnull()),
    'date'
].head(10)
)
apple_master_fund = apple_master[
    apple_master['revenue_total'].notnull()
].copy()

print(apple_master_fund[['revenue_total', 'close']].describe())

apple_master_fund.to_csv("aapl_master_cleaned_2017_2025.csv", index=False)

apple_master_fund.head(200).to_csv("aapl_master_cleaned_SAMPLE_200rows.csv", index=False)
print("saved sample:", "aapl_master_cleaned_SAMPLE_200rows.csv", "shape:", apple_master_fund.head(200).shape)


