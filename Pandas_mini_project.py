import pandas as pd

data = {
    "order_id": [1,2,3,4,5,6,7,8,9,10],
    "order_date": [
        "2024-01-05","2024-01-10","2024-02-15","2024-02-20","2024-03-01",
        "2024-03-05","2024-03-15","2024-04-01","2024-04-10","2024-04-20"
    ],
    "region": ["East","West","East","South","West","East","South","West","East","South"],
    "product": ["Laptop","Phone","Tablet","Laptop","Phone","Tablet","Laptop","Phone","Tablet","Laptop"],
    "sales": [800,500,300,900,700,400,1000,650,350,1200],
    "profit": [80,50,30,90,70,40,120,65,35,150],
    "customer_id": [101,102,103,101,104,102,105,103,101,104]
}

df = pd.DataFrame(data)
df["order_date"] = pd.to_datetime(df["order_date"])

print(df.isnull().sum())
print(df.duplicated().sum())

#1. SALES BY REGION
piv=df.pivot_table(values="sales",index="region",aggfunc="sum")
print(piv)
group=df.groupby("region")["sales"].sum().sort_values(ascending=False)
print(group)

#2.MONTHLY SALES TREND
df["month"]=df["order_date"].dt.month
month=df.groupby("month")["sales"].sum()
print(month)

#3.TOP PRODUCT
top_product=df.groupby("product")["sales"].sum().sort_values(ascending=False).head(1)
print(top_product)

#4.TOP CUSTOMER
top_customer=df.groupby("customer_id")["sales"].sum().sort_values(ascending=False).head(1)
print(top_customer)

#5.PROFIT BY REGION
profit_region=df.groupby("region")["profit"].sum()
print(profit_region)

#6.AVERAGE VALUES
Avg=df["sales"].mean()
print(Avg)

#7.ORDERS PER REGION 
Order=df["region"].value_counts()
print(Order)

# BAR CHART 
import matplotlib.pyplot as plt

sales_region = df.groupby("region")["sales"].sum()

sales_region.plot(kind="bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.show()


# BUSINESS INSIGHTS
#1.“South region contributes the highest total sales, indicating strong market performance in this region.”
#2.“Laptop is the top-performing product, generating the highest revenue among all products.”
#3.“Customer 101 is the highest contributing customer, indicating potential for customer retention strategies.”
#4.“Sales peak in April, showing a strong upward trend over time.”