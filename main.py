# Seatworkk 2 - Second Quarter
from pyscript import display, document




def intrams_checker(event):
    document.getElementById('output').innerHTML = ' '
    document.getElementById('image').innerHTML = ' '
    
    registration = document.querySelector('input[name="registration"]:checked').value
    clearance = document.querySelector('input[name="clearance"]:checked').value
    grade_level = int(document.getElementById('level').value)
    section = document.getElementById('section').value

    if registration != 'registered':
        display(f'Not eligible: student Ask your PE teacher regarding the online registraton.', target='output')
    elif clearance != 'cleared':
        display(f'Not eligible: medical clearance required. Go to the clinic and secure your clearance.', target='output')
    elif section == 'emerald':
        display(f'Congratulations! You are part of the ...', target='output')
        if grade_level == 7 or grade_level == 10:
            document.getElementById("image").innerHTML = '<img src= greenhornets.jpg width="200">'

        elif grade_level == 8 or grade_level == 9:
            document.getElementById("image").innerHTML = '<img src= redbulldogs.jpg width="200">'
    elif section == 'ruby':
        display(f'Congratulations! You are part of the ...', target='output')
        if grade_level == 7 or grade_level == 10:
            document.getElementById("image").innerHTML = '<img src= yellowtigers.jpg width="200">'
        elif grade_level == 8 or grade_level == 9:
            document.getElementById("image").innerHTML = '<img src= bluebears.jpg width="200">'