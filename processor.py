from reader import reader_json
def total_cost(path: str)->list[dict] | None:
    order_data=reader_json(path)
    data_cumulative=[]
    for i in order_data:
        storing_data_total={}
        storing_data_total["total"]=0
        storing_data_total["order_i"]=i["order_id"]
        storing_data_total["customer"]=i.get("customer", {}).get("name")
        for j in i["items"]:
            storing_data_total["total"]+=j['price']
        data_cumulative.append(storing_data_total)
    return data_cumulative