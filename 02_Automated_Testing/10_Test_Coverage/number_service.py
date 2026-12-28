########################################################
# Application Logic
########################################################

def ClassifyNumber(No):

    if No > 0:

        return "Positive"

    elif No < 0:

        return "Negative"

    else:

        return "Zero"
    
def CheckStatus(Active):

    Status = "Inactive"

    if Active:

        Status = "Active"

    return Status