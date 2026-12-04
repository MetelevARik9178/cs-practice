def csv_to_records(text):
    data = []
    head, *lines = text.split('\n')
    head = head.split(',')
    for q in range(len(lines) - 1):
        line = lines[q]
        line = line.split(',')
        record = {}
        for i in range(len(line)):
            record[head[i].strip()] = line[i].strip()
        data.append(record)
    return data

def parse_settings(lines):
    records = {}
    flag = True
    data = []
    for line in lines:
        if line != "" and line != None:
            if flag:
                if line[0] == '#':
                    continue
                if ':' in line:
                    key, value = line.split(':')
                else:
                    continue
                value = value.strip()
                value = value.replace(',', '.')
                if value == "":
                    flag = False
                    data = []
                    continue
                if if_int(value):
                    value = int(value)
                else:
                    if if_bool(value):
                        value = bool(value)
                    else:
                        if if_float(value):
                            value = float(value)
                records[key] = value
            else:
                data.append(line[4:])
        else:
            continue
    if data != []:
        records[key] = data
    return records

def if_int(string):
    try:
        int(string)
        return True
    except ValueError:
        return False

def if_float(string):
    try:
        float(string)
        return True
    except ValueError:
        return False

def if_bool(string):
    if string == "true" or string == "false":
        return True
    else:
        False

def merge_by_key(rows, extra, key):
    if rows[0][key] in extra:
        extra_pair = list(extra[rows[0][key]].items())
        
        rows[0][extra_pair[0][0]] = rows[0].get(extra_pair[0][1], extra_pair[0][1])
    return(rows)

def records_to_json(records):
    return 0

print(csv_to_records("id, город \n1, Азов \n2,Шахты\n"))
print(parse_settings(["# отчёт", "title: Отчёт за март", "decimals: 1,3", "active: true", "columns:", "  - город", "  - цена"]))
print(merge_by_key([{"id": "1", "город": "Азов"}], {"1": {"регион": "Ростовская"}}, "id"))