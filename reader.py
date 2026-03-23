import json
def reader_json(path: str)->list[dict] | None:
    '''Here we are checking the path is correct or not and whether json file exisists or not using this function'''
    try:
        with open(path,'r') as f:
            json_file=json.load(f)  
            return json_file
    except FileNotFoundError:
        return None
