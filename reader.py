def read_to_list(filepath):
    with open(filepath,'r') as f:
        line_list=[f.readline().strip().split(',') for line in f]
        return line_list
print(read_to_list('network_traffic.log'))