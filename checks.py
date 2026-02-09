from reader import read_to_list

def check_source(filepath):
    check=read_to_list(filepath)
    public=[l for l in check if not l[1].startswith('10.')  and not l[1].startswith('192.168')]
    return public

