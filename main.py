studentStephen = {
    "name": "Stephen Easley-Walsh",  # name is a string
    "year": 1984,                    # year is an integer
    "paid": True,                    # paid is a boolean
    "subjects": ["AES", "Maths", "Programming", "Physics"]  # subjects is a list
}

studentJack = {
    "name": "Jack Pumpkin",
    "year": 1990,
    "paid": False,
    "subjects": ["AES", "Maths", "Programming", "Chemistry"]
}

print(studentStephen["name"], "is studying", studentStephen["subjects"])
print(studentJack["name"], "was born in", studentJack["year"])