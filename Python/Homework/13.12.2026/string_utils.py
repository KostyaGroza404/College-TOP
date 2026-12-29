def upi(text):
    up_text = text.upper()
    return up_text

def lon(text):
    num = len(text)
    return num

def palin(text):
    if text == text[::-1]:
        return True
    else:
        return False

# print(upi("music"))
# print(lon("world"))
# print(palin("pipis")) # есть такие молюски вроде
# print(palin("pipis sipip"))