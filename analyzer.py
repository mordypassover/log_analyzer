from reader import read_to_list
from checks import check_source, check_unsafe_source, check_time, check_oversize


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

def analyze_unsafe(filepath):
    analysis = {}
    unsafe_source = check_unsafe_source(filepath)
    outer_source = check_source(filepath)
    oversize = check_oversize(filepath)
    night = check_time(filepath)
    for line in read_to_list(filepath):
        problems = []
        if line in outer_source:
            problems.append("EXTERNAL_IP")
        if line in unsafe_source:
            problems.append("SENSITIVE_PORT")
        if line in oversize:
            problems.append("LARGE_PACKET")
        if line in night:
            problems.append("NIGHT_ACTIVITY")

        if problems:
            analysis[line[1]] = problems
    return analysis

def analyze_2plus_unsafe(filepath):
    all_unsafe=analyze_unsafe(filepath)
    analysis={key:val for key,val in all_unsafe.items() if len(val)>=2}
    return analysis
