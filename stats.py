def word_counter(text :str):
    count=text.split()
    
    return len(count)

def char_apperance(text:str):
    chars = list(text.lower())
    char_counter={}
    for  char in chars :
        if char in char_counter:
            char_counter[char] +=1
        else:
            char_counter[char]=1
    return char_counter

def sort_on(items):
    return items["nums"]


def char_count(chars:dict):
    sorted_list=[]
    for char,count in chars.items():
        if not char.isalpha():
            continue
        sorted_list.append({"char":char,"nums":count})
    
    sorted_list.sort(reverse=True,key=sort_on)
    
    return sorted_list
        
        


