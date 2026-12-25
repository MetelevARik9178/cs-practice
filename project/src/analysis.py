def mid_BHK(list):
    mid = 0
    for i in range(len(list)):
        mid += int(list[i]['BHK'])
    return mid / len(list)

def category_with_the_biggest(list):
    maxi = 0
    ans = ''
    for i in range(len(list)):
        maxi = max(maxi, int(list[i]['Rent']))
        ans = list[i]['City']
    return ans

def count_size_may(list):
    ans = 0
    for i in range(len(list)):
        if list[i]['Posted On'][5:7] == '05':
            ans += int(list[i]['Size'])
    return ans

def Mumbai_vs_Kolkata(list):
    Mumbai = 0
    how_Mumbai = 0
    Kolkata = 0
    how_Kolkata = 0
    for i in range(len(list)):
        if list[i]['City'] == 'Mumbai':
            Mumbai += int(list[i]['Rent'])
            how_Mumbai += 1
        if list[i]['City'] == 'Kolkata':
            Mumbai += int(list[i]['Rent'])
            how_Kolkata += 1
    Mumbai /= how_Mumbai
    Kolkata /= how_Kolkata
    if Mumbai > Kolkata:
        return 'В Мумбаи средняя стоимость недвижемости больше, чем в Калькутте на', Mumbai - Kolkata
    elif Kolkata > Mumbai:
        return 'В Калькутте средняя стоимость недвижемости больше, чем в Мумбаи на', Kolkata - Mumbai
    else:
        return 'Я сам в шоке, но их там одинаковое количество. К слову, с наступающим', 2027

def divide_Rent_by_Size(list):
    ans = 0
    for i in range(len(list)):
        ans += int(list[i]['Rent'])/int(list[i]['Size'])
    return ans / len(list)

def rent(list):
    ans = []
    for i in range(len(list)):
        ans.append(int(list[i]['Rent']))
    return ans

def size(list):
    ans = []
    for i in range(len(list)):
        ans.append(int(list[i]['Size']))
    return ans

def rent_size(list):
    ans = []
    for i in range(len(list)):
        ans.append([int(list[i]['Rent']), int(list[i]['Size'])])
    return ans

def count_date(list):
    ans = []
    date = []
    count_date_book = {}
    count_date = {}
    for i in range(len(list)):
        count_date_book[list[i]['Posted On']] = count_date_book.get(list[i]['Posted On'], 0) + int(list[i]['Rent']) / int(list[i]['Size'])
        count_date[list[i]['Posted On']] = count_date.get(list[i]['Posted On'], 0) + 1
        if count_date[list[i]['Posted On']] == 1:
            date.append(list[i]['Posted On'])
    date = sorted(date)
    for i in range(len(count_date)):
        ans.append(count_date_book[date[i]] / count_date[date[i]])
    return [date, ans]

def count_city(list):
    ans = []
    date = []
    count_date_book = {}
    count_date = {}
    for i in range(len(list)):
        count_date_book[list[i]['City']] = count_date_book.get(list[i]['City'], 0) + int(list[i]['Rent']) / int(list[i]['Size'])
        count_date[list[i]['City']] = count_date.get(list[i]['City'], 0) + 1
        if count_date[list[i]['City']] == 1:
            date.append(list[i]['City'])
    date = sorted(date)
    for i in range(len(count_date)):
        ans.append(count_date_book[date[i]] / count_date[date[i]])
    return [date, ans]

def divide_Rent_by_Size_not_mid(list):
    ans = []
    for i in range(len(list)):
        ans.append(int(list[i]['Rent'])/int(list[i]['Size']))
    return ans 
                           