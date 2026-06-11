input1 = input("Enter a string: ")
def check_repeat_string(input1):
    str_inc = ''
    for i in range(len(input1) - 2):
       if i < len(input1) - 2 and input1[i] == input1[i + 1] == input1[i + 2]:
            if input1[i] not in str_inc:
                str_inc += input1[i]
    return print(str_inc)

check_repeat_string(input1)