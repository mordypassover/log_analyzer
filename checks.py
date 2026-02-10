from reader import read_to_list

def check_source(filepath):
    check=read_to_list(filepath)
    public=[l for l in check if not l[1].startswith('10.')  and not l[1].startswith('192.168')]
    return public

def check_unsafe_source(filepath):
    check=check_source(filepath)
    unsafe=[l for l in check if l[3] in ['22','23','3389']]
    return unsafe

def check_oversize(filepath):
    check=read_to_list(filepath)
    oversize=[l for l in check if int(l[-1])>5000]
    return oversize

def check_time(filepath):
    data = read_to_list(filepath)
    return [l for l in data if int(l[0].split()[1].split(':')[0]) < 6]