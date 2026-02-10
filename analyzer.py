from reader import read_to_list
def analyze_size(filepath):
    check=[l +['LARGE'] if int(l[-1])>5000 else  l+['NORMAL'] for l in read_to_list(filepath)]
    return check
