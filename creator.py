from pyscript import document

CREATOR = {
    "name": "Ethan Tuvilla",
    "tagline": "10-Ruby, Sta. Ana",
    "about": (
        "Hoop. Eat. Sleep. Repeat."
    ),
    "interests": [
        "Natural philosophy",
        "Astronomy from Sir Galilei",
        "Quadrivium",
    ],
    "hobbies": [
        "Throwing balls inside a farmer's basket",
        "Witchcraft",
        "Jousting with my foolish accomplices",
    ],
    "dreams": [
        "Becoming of the king's royal guard",
        "Courting milady",
    ],
    "quote": "I hate you 3000",
    "quote_author": "Dr. Doom",
}


def fill_text(element_id, text):
    document.getElementById(element_id).textContent = text


def fill_list(element_id, items):
    list_box = document.getElementById(element_id)
    for item in items:
        entry = document.createElement("li")
        entry.textContent = item
        list_box.appendChild(entry)


fill_text("creator-name", CREATOR["name"])
fill_text("creator-tagline", CREATOR["tagline"])
fill_text("creator-about", CREATOR["about"])
fill_text("creator-quote", CREATOR["quote"])
fill_text("creator-quote-author", "- " + CREATOR["quote_author"])
fill_list("creator-interests", CREATOR["interests"])
fill_list("creator-hobbies", CREATOR["hobbies"])
fill_list("creator-dreams", CREATOR["dreams"])
