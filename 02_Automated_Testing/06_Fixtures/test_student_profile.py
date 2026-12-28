########################################################
# Testing Student Profile
########################################################

def test_student_name(student_data):

    assert student_data["name"] == "Samarth"


def test_student_age(student_data):

    assert student_data["age"] == 20