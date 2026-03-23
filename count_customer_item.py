from reader import reader_json
def count_customer_item(path: str)->dict[str,int] | None:
    orders=reader_json(path)
    count_items_customer={}
    for i in orders:
        if i.get("customer") and i.get("items"):
            customer=i.get("customer", {}).get("name")
        for j in i.get('items') or []:
            count_items_customer[customer]=count_items_customer.get(customer,0)+1
    return count_items_customer



        
