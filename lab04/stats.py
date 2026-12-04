import sys

def parse_record(line):
    line = line.split(';').replace(' ', '')
    if len(line) == 3:
        if line[0] != '':
            if line[1] != '':
                if if_float(line[1]):
                    if line[2] != '':
                        return {'city': line[0], 'temperature': float(line[1]), 'date': line[2]}
                    else:
                        raise ValueError('Нет даты')
                else:
                    raise ValueError('Температура кривая какая-то')
            else:
                raise ValueError('Нет температуры')
        else:
            raise ValueError('Нет города')
    else:
        raise ValueError('Строк не хватает')
        

def read_valid(lines):
    good_lines = []
    for line in lines:
        try:
            parse_record(line)
        except ValueError:
            continue
        else:
            good_lines.append(parse_record(line))
    return good_lines

def average_by_city(records):
    average_temp = {}
    i = {}
    for record in records:
        i[record['city']] = i.get(record['city'], 0) + 1
        average_temp[record['city']] = round((average_temp.get(record['city'], 0) * (i[record['city']] - 1) + record['temperature']) / i[record['city']], 1)
    return average_temp

def warmest_city(records):
    max_temp = -1000
    max_city = ''
    average_temp = average_by_city(records)
    cities_temps = list(average_temp.items())
    for city_temp in cities_temps:
        if city_temp[1] > max_temp:
            max_temp = city_temp[1]
            max_city = city_temp[0]
    return max_city
        
def if_float(a):
    try:
        float(a)
    except TypeError:
        return False
    else:
        return True