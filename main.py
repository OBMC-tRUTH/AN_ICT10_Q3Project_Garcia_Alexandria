from pyscript import document

def check_password(event):
    event.preventDefault() 
    result = document.getElementById("result")
    password = document.getElementById("password").value
    if not any(char.isalpha() for char in password):
        result.innerHTML = "Password must contain at least one letter"
    elif not any(char.isdigit() for char in password):
        result.innerHTML = "Password must contain at least one number"
    elif len(password) < 10: 
        result.innerHTML = "Password must be at least 10 characters long"
    else:
        result.innerHTML = "Password is acceptable."

def function(event):
    registration = document.getElementById("registration").checked
    clearance = document.getElementById("clearance").checked 
    Section = document.getElementById("section").value 

    if registration and clearance:  

        if Section == "Yellow":
            team = "Yellow Tigers" 
            color = "yellow"
        elif Section == "Green":
            team = "Green Hornets" 
            color = "green"
        elif Section == "Red":
            team = "Red Bulldogs" 
            color = "red"
        elif Section == "Blue":
            team = "Blue Bears" 
            color = "blue"
        

        document.getElementById("result").innerHTML = "You are able to join the Intramurals. Your team is the " + team + "."
        document.getElementById("result").style.color = color

    else:
        if not registration and not clearance:
            document.getElementById("result").innerHTML = "Please register online and secure medical clearance."
        elif not registration:
            document.getElementById("result").innerHTML = "Please register online first."
        elif not clearance:
            document.getElementById("result").innerHTML = "Please secure medical clearance."
        else:
            document.getElementById("result").innerHTML = "You are not able to join the Intramurals."

def show_players(event):
    players = [
        "Ayson, K.",
        "Basilio, B.",
        "Basilio, S",
        "Becker, Y.",
        "Buñag, E.",
        "Castro, S.",
        "Capati, M",
        "Chua, J.",
        "Crisostomo, A.",
        "David, V.",
        "Dizon, S.",
        "Dumandan, M.",
        "Ferrer, S.",
        "Galang, G.",
        "Garcia, A.",
        "Gorospe, K.",
        "Joson, M.",
        "Marcelo, C.",
        "Manaloto, Z.",
        "Muyrong, A.",
        "Pangilinan, Z",
        "Panlaqui, M",
        "Pare, T.",
        "Ponio, M.",
        "Sunga, Q.",
        "Sze, D.",
        "Wijangco, P.",
        "Yabut, T."
    ]
    ul = document.getElementById("players-list")
    ul.innerHTML = ""
    for i, person in enumerate(players, start=1):
        li = document.createElement("li")
        li.innerText = str(i) + ") " + person
        ul.appendChild(li)


