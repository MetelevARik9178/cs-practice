import analysis
# import numpy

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

war = analysis.Mumbai_vs_Kolkata(big_list)

# values = np.array(analysis.rent(big_list))

with open('results/answers.txt', 'w', encoding='utf-8') as f:
    print('Строк прочитано: %d' %hml, file=f)
    print('Среднее количество комнат: %4.2f' %analysis.mid_BHK(big_list), file=f)
    print('Город с самой дорогой недвижемостью: %s' %analysis.category_with_the_biggest(big_list), file=f)
    print('Общая площадь недвижемости, выставленная в мае: %d квадратных футов' %analysis.count_size_may(big_list), file=f)
    print('%s %d $' %(war[0], war[1]), file=f)
    print('Средняя стоимасть одного квадратного фута: %.2f $' %analysis.divide_Rent_by_Size(big_list), file=f)
    
