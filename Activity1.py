my_dict = {'id1' : {'name' : 'Yash' , 'class' : 'V' , 'subject_integration' : 'English , Math , Science'} , 
'id2': {'name':'Daniel' , 'class' : 'IX' , 'subject_integration': 'Commerce, Math, English'} , 
'id3': {'name': 'Sarah', 'class' : 'X', 'subject_integration' : 'English, Maths, Art' },
'id4': {'name':'Daniel' , 'class' : 'IX' , 'subject_integration': 'Commerce, Math, English'}}

result = {}
seen_keys = []

for student_id, details in my_dict.items():
    unique_key = details['name'], details['class'], details['subject_integration']

    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        result[student_id] = details

for k, v in result.items():
    print(k,  ":",  v)
