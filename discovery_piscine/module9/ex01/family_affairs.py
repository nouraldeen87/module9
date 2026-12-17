#!/usr/bin/python3
def find_the_redheads(dic):
    red_list=[]
    for i,j in dic.items():
        if j=="red":
            red_list.append(i)
    return red_list


dupont_family = {
"florian": "red",
"marie": "blond",
"virginie": "brunette",
"david": "red",
"franck": "red"
}
print(find_the_redheads(dupont_family))