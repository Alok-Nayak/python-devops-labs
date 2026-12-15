
def string_validate(s):

    char = list(s)

    alnum_flag = False
    alpha_flag = False
    digit_flag = False
    lower_flag = False
    upper_flag = False

    for i in char:
        if (i.isupper()):
            upper_flag = True
        if (i.isalpha()):
            alpha_flag = True
        if (i.isdigit()):
            digit_flag = True
        if (i.islower()):
            lower_flag = True
        if (i.isalnum()):
            alnum_flag = True

    return (alnum_flag, alpha_flag, digit_flag, lower_flag, upper_flag)

if __name__ == '__main__':
    s = input()

    for i in (string_validate(s)):
        print(i)