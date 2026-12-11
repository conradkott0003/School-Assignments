some_list = [8, 9, 2, 1]
def minimum(some_list) :
    a = some_list[0]
    for x in range(1, len(some_list)):
       if some_list[x] < a:
          a = some_list[x]
    return a
print(minimum(some_list))
