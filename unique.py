from reader import reader_json
def unique_product(path: str)->set[str] | None:
    items_data=reader_json(path)
    list_items=set()
    for i in items_data:
        if i.get("items"):
            for j in i.get("items"):
                list_items.add(j['product'])
    return list_items

