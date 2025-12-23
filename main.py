from utils.math_utils import add,is_even

from utils.string_utils import validate_name,capitalise

from utils.logger_utils import log

if __name__ == '__main__':
    try:
        log("info", "Application started")
        log("warning", "Low disk space", disk="5GB")
        log("error", "Login failed", user="siva", ip="127.0.0.1")

        # print(add(1,2))
        # print(is_even(13))
        # print(validate_name("vikram"))
        # print(capitalise("aadithya3"))
    except Exception as e:
        print("Error : ",e)
