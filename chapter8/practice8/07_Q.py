def rem (l, word):
    # for item in l:
    #     l.remove(word)
    #     return l

    n = []
    for item in l:
        if not(item == word):
            n.append(item.strip(word))
    return n        
l =["ravi", "rohan", "rahul", "an"]

print(rem(l, "an"))