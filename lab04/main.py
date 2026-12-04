import sys
from stats import average_by_city, read_valid, warmest_city

lines = sys.stdin.read().splitlines()
len_lines = len(lines)
total = {}
count = {}
for line in lines:
    if line == '':
        len_lines -= 1
for line in read_valid(lines):
    city = line['city']
    temp = line['temperature']
    date = line['date']
    total[city] = total.get(city, 0) + float(temp)
    count[city] = count.get(city, 0) + 1
best = ""
for city in total:
    if best == "" or total[city] / count[city] > total[best] / count[best]:
        best = city
print(len(read_valid(lines)))
print(len_lines - len(read_valid(lines)))
print(total[best] / count[best])