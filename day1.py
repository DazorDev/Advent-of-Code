
testData = [
    "L68",
    "L30",
    "R48",
    "L5",
    "R60",
    "L55",
    "L1",
    "L99",
    "R14",
    "L82"
]

def parse_data(line: str) -> int:
    return (-1 if line[0] == "L" else 1) * int(line[1:])

def number_of_0_hits(a, b) -> tuple[int, int]:
    acc = 0
    while b != 0:
        a = (a + (-1 if b < 0 else 1) + 100) % 100
        b +=  1 if b < 0 else -1
        if a == 0:
            acc += 1
    return a, acc

test_file = "/home/dazor/Downloads/test.txt"

if __name__ == "__main__":

    def main():
        with open(test_file, "r") as file:
            testData = file.readlines()
        acc = 50
        around = 0
        for line in testData:
            data = parse_data(line)
            acc, around_t = number_of_0_hits(acc, data)
            print(f"{number_of_0_hits(acc, data)=}")
            around += around_t
        print(around)

    main()
