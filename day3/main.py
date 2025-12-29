def find_highest_two_digit(text: str) -> int:
    maximum = 0
    first_digit = text[0]
    for el in text[1:]:
        maximum = max(maximum, int(first_digit + el))
        first_digit = max(first_digit, el)
    return maximum


test_data = (
        "987654321111111\n"
        "811111111111119\n"
        "234234234234278\n"
        "818181911112111\n"
        )

def main():
    val = (find_highest_twelve_digit(n) for n in test_data.splitlines())
    print(list(val))
    print(sum(val))

if __name__ == "__main__":
    main()
