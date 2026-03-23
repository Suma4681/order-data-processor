from processor import total_cost

def customer_spend(path: str)->dict[str,int] | None:
    load_data=total_cost(path)
    storing_customer_spend={}
    for i in load_data:
        if i.get("customer") and i.get("customer")  not in storing_customer_spend:
            storing_customer_spend[i.get("customer")]=i.get("total",0)
        else:
            storing_customer_spend[i.get("customer")]+=i.get("total")
    return storing_customer_spend


