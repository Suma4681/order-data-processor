import csv
def csv_reader(path: str)-> list[dict] | None:
    try:
        with open(path,'r') as f:
            csv_reader=csv.DictReader(f)
            return list(csv_reader)
    except FileNotFoundError:
        return None