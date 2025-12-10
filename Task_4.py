def  merge_guest_lists(*lists):
    new_list = []
    for list in lists:
        for name in list:
            if name not in new_list:
                new_list.append(name)
    new_list.sort()
    return new_list
list1 = ["ліза" , "катя" ,"даша"]
list2 = ["діма" , "вова" ,"влад"]
list3 = ["ліза" , "артур" ,"сергій"]
print(merge_guest_lists(list1 , list2 , list3))