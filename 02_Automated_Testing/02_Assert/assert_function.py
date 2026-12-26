########################################################
# Function Testing Using Assert
########################################################

def CheckEven(No):
    return No % 2 == 0

def test_check_even():
    assert CheckEven(10) is True, "10 is even"
    assert CheckEven(7) is False, "7 is odd"
    assert CheckEven(0) is True, "0 is even"
    assert CheckEven(-4) is True, "-4 is even"

    print("All test cases passed")


def main():

    test_check_even()


if __name__ == "__main__":
    main()