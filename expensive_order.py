from reader import reader_json
def expensive_order(path: str,threshold: int)->list[dict] | None:
    list_orders=reader_json(path)
    
    list_above_threshold=[]
    for i in list_orders:
        storing_data_total={}
        storing_data_total["total"]=0
        storing_data_total["order_i"]=i["order_id"]
        storing_data_total["customer"]=i.get("customer", {}).get("name")
        for j in i["items"]:
            storing_data_total["total"]+=j['price']
        if storing_data_total["total"]>threshold:
            list_above_threshold.append(storing_data_total)
    return list_above_threshold


