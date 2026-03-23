from reader import reader_json
def product_group_customer(path: str)->dict[str,list[str]] | None:
    order_data=reader_json(path)
    data_cumulative={}
    for i in order_data:
        if i.get("customer"):
            if i.get("customer", {}).get("name") not in data_cumulative:
                data_cumulative[i.get("customer", {}).get("name")]=[]
            for j in i["items"]:
                data_cumulative[i.get("customer").get("name")].append(j['product'])
    return data_cumulative
