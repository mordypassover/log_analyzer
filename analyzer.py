from reader import read_to_list

def analyze_size(filepath):
    check=[l +['LARGE'] if int(l[-1])>5000 else  l+['NORMAL'] for l in read_to_list(filepath)]
    return check

def cnt_source(filepath):
    check=read_to_list(filepath)
    cnt_dict={}
    for l in check:
        if l[1] not in cnt_dict:
            cnt_dict[l[1]]=1
        else:
            cnt_dict[l[1]]+=1
    return cnt_dict

def port_source_dict(filepath):
    check=read_to_list(filepath)
    port_dict={l[-3]:l[-2]  for l in check}
    return port_dict
