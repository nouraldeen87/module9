
#!/usr/bin/python3

def find_the_redheads(dic):
    red_list = filter(lambda name: dic[name] == "red", dic.keys())
    return list(red_list)


dupont_family = {
    "florian": "red",
    "marie": "blond",
    "virginie": "brunette",
    "david": "red",
    "franck": "red"
}

print(find_the_redheads(dupont_family))
