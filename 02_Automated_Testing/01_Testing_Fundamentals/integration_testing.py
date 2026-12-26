########################################################
# Integration Testing
########################################################

def CalculateTotal(Prices):
    return sum(Prices)

def ApplyDiscount(Total):
    return Total * 0.90

def GenerateBill(Prices):
    Total = CalculateTotal(Prices)
    FinalAmount = ApplyDiscount(Total)
    return FinalAmount

def test_generate_bill():
    assert GenerateBill([100, 200, 200]) == 450
    assert GenerateBill([500,500]) == 900
    assert GenerateBill([0]) == 0
    
    print("Integration tests passed")
    
def main():
    test_generate_bill()
    
if __name__ == "__main__":
    main()