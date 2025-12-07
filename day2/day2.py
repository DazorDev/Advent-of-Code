def parse(text: str) -> tuple[int, int]:
    x, y, *_ = map(int, text.split("-"))
    return (x,y)

def check_if_number_repeats_once(num: int) -> bool:
    number_str = str(num)
    length = len(number_str)
    if length % 2 != 0:
        return False
    middle = length // 2
    return number_str[:middle] == number_str[middle:]

def check_if_number_repeats(num: int) -> bool:
    number_str = str(num)
    repeats_every = len(number_str) // 2
    for i in range(repeats_every, 0, -1):
        if len(number_str) % i != 0:
            continue
        comparison_string = number_str[0:i]
        found_repeating = True
        for j in range(i, len(number_str), i):
            found_repeating &= comparison_string == number_str[j:j+i]
        if found_repeating:
            return True
    return False

if __name__ == "__main__":

    def main():
        text = "655-1102,2949-4331,885300-1098691,1867-2844,20-43,4382100-4484893,781681037-781860439,647601-734894,2-16,180-238,195135887-195258082,47-64,4392-6414,6470-10044,345-600,5353503564-5353567532,124142-198665,1151882036-1151931750,6666551471-6666743820,207368-302426,5457772-5654349,72969293-73018196,71-109,46428150-46507525,15955-26536,65620-107801,1255-1813,427058-455196,333968-391876,482446-514820,45504-61820,36235767-36468253,23249929-23312800,5210718-5346163,648632326-648673051,116-173,752508-837824"
        number_ranges = (parse(_range) for _range in text.split(","))
        number_ranges = (range(x,y+1) for x,y in number_ranges)
        number_ranges = (num for _range in number_ranges for num in _range if check_if_number_repeats(num))
        print(sum(number_ranges))

    main()
