#!/usr/bin/python3
def array_of_names(dic):
    new_list=[]
    for i,j in dic.items():
        full_name = i.capitalize() +" " +j.capitalize()
        new_list.append(full_name)
    return new_list


persons = {
"jean": "valjean",
"grace": "hopper",
"xavier": "niel",
"fifi": "brindacier"
}

print(array_of_names(persons))