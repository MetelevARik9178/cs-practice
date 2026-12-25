import analysis as ana
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

csv = open("data/House_Rent_Dataset.csv")
big_list = []
flag_01 = True
hml = 0
for line in csv:
    hml += 1
    if flag_01:
        headings = line.split(',')
        headings[-1] = headings[-1][:-2]
        flag_01 = False
    else:
        string_dictionary = {}
        line = line.split(',')
        line[-1] = line[-1][:-2]
        flag_02 = False
        destruction = []
        c = 0
        i = 0
        while i < len(line):
            if line[i][0] == '"' or flag_02:
                if flag_02 and line[i][-1] != '"':
                    c += 1
                    line[i] = ', ' + line[i]
                flag_02 = True
                if line[i][-1] == '"' and flag_02:
                    flag_02 = False
                    c += 1
            string_dictionary[headings[i - c]] = string_dictionary.get(headings[i - c], '') + line[i]
            i += 1
        big_list.append(string_dictionary)

values = np.array(ana.rent(big_list))

print(values.shape)
print(values.mean(), values.max())

above_average = values[values > values.mean()]

print(len(above_average))

table = np.array(ana.rent_size(big_list))

print(table.shape)
print(table[:5, :2])

war = ana.Mumbai_vs_Kolkata(big_list)

with open('results/answers.txt', 'w', encoding='utf-8') as f:
    print('Строк прочитано: %d' %hml, file=f)
    print('Среднее количество комнат: %4.2f' %ana.mid_BHK(big_list), file=f)
    print('Город с самой дорогой недвижемостью: %s' %ana.category_with_the_biggest(big_list), file=f)
    print('Общая площадь недвижемости, выставленная в мае: %d квадратных футов' %ana.count_size_may(big_list), file=f)
    print('%s %d $' %(war[0], war[1]), file=f)
    print('Средняя стоимасть одного квадратного фута: %.2f $' %ana.divide_Rent_by_Size(big_list), file=f)
    
charts = Path("charts")
charts.mkdir(exist_ok=True)

count_date = ana.count_date(big_list)
days = count_date[0]
paid1 = count_date[1]
fig1, ax1 = plt.subplots()
ax1.set_title('цена за один квадратный фут в разное время')
ax1.set_xlabel('дата')
ax1.set_ylabel('цена за один квадратный фут')
ax1.plot(days, paid1)
ax1.set_xticks(days[::20])
ax1.grid()
plt.savefig(charts/'01_every_day.png', dpi=150)

count_city = ana.count_city(big_list)
citys = count_city[0]
paid2 = count_city[1]
fig2, ax2 = plt.subplots()
bars = ax2.bar(citys, paid2)
ax2.set_title('цена за один квадратный фут в разных городах')
ax2.set_xlabel('город')
ax2.set_ylabel('цена за один квадратный фут')
ax2.bar_label(bars)
plt.savefig(charts/'02_citys.png', dpi=150)

count_hm = np.array(ana.divide_Rent_by_Size_not_mid(big_list))
fig3, ax3 = plt.subplots()
ax3.set_title('гистограмма по цене за один квадратный фут')
ax3.set_xlabel('цена за один квадратный фут')
ax3.set_ylabel('Число недвижемости с таким ценником')
ax3.hist(count_hm, bins=200)
ax3.grid(axis='y')
plt.savefig(charts/'03_count_rent_by_size.png', dpi=150)

study_hours = ana.rent(big_list)
test_score = ana.size(big_list)
fig4, ax4 = plt.subplots()
ax4.set_title('зависимость цены от площади')
ax4.set_xlabel('цена')
ax4.set_ylabel('площадь')
ax4.scatter(study_hours, test_score, s=1)
plt.savefig(charts/'04_rent_size.png', dpi=150)

