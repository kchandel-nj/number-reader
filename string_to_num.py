def string_to_num(string: str) -> str:
    str_arr = string.strip().lower().split(" ")
    running_num = 0

    # Find the significant figure
    match str_arr[0]:
        case "zero":
            # Edge case if "zero"
            running_num = 0
            return str(running_num)
        case "one":
            running_num = 1
        case "two":
            running_num = 2
        case "three":
            running_num = 3
        case "four":
            running_num = 4
        case "five":
            running_num = 5
        case "six":
            running_num = 6
        case "seven":
            running_num = 7
        case "eight":
            running_num = 8
        case "nine":
            running_num = 9
        case "ten":
                running_num = 10
        case _:
            raise ValueError("Unknown Number or nonstandard expression.")

    # Add the zeroes
    for part in range(1, str_arr.__len__()):
        if str_arr[part] == "hundred":
            running_num *= 100
        elif str_arr[part] == "thousand":
            running_num *= 1000
        elif str_arr[part] == "million":
            running_num *= 1000000
        elif str_arr[part] == "billion":
            running_num *= 1000000000
        else:
            raise ValueError("Unknown or unprogrammed decimal groups.")

    # Add the commas
    running_num_split = list(str(running_num))
    count = 1
    for digit in reversed(range(running_num_split.__len__())):
        if count % 3 == 0:
            running_num_split.insert(digit, ",")
            count += 1
        else:
            count += 1

    # Create a clean string
    returned = ""
    if running_num_split[0] == ",":
        # Remove the leading comma if it's there
        running_num_split.pop(0)
    # Turn it back into a clean string with no list parts
    for char in range(0, running_num_split.__len__()):
        returned += running_num_split[char]
    
    return returned

print(string_to_num("Two hundred thousand"))
print(string_to_num("Two hundred million"))
print(string_to_num("Two million"))
print(string_to_num("Two million billion"))
print(string_to_num("Ten billion"))
print(string_to_num("Ten"))
print(string_to_num("Ten "))