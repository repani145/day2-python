def capitalise(s):
    return s.capitalize()


def validate_name(name):
    if not len(name): raise Exception("name can't be empty")
    if not name.isalpha(): raise Exception("name should contain only charecters")
    return True

