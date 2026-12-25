import analysis

csv = open("data/House_Rent_Dataset.csv")
big_list = []
flag_01 = True
for line in csv:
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
        print(string_dictionary)
        big_list.append(string_dictionary)
