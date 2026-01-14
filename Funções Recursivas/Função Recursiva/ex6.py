def string_vertical(s):
    if len(s) == 0:
        return ''
    else:
        print(s[0])
        return string_vertical(s[1:])
print(string_vertical('arara'))


 