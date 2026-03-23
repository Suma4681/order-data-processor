
from csv_reader import csv_reader
from processor import total_cost
from customer_spend import customer_spend
from product_group_customer import product_group_customer

def main():
    print("Customer Data:")
    print(csv_reader(path_customer_path))
    print("\nTotal Cost of Each Order:")
    print(total_cost(Path_order_path))
    print("\nTotal Spend by Each Customer:")
    print(customer_spend(Path_order_path))
    print("\nProducts Grouped by Customer:")
    print(product_group_customer(Path_order_path))
def path(path: str)->str:
    return path
Path_order_path=path("project_recap/data/order.json")
path_customer_path=path("project_recap/data/customer.csv")

if __name__ == "__main__":
    main()