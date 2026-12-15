from html import escape

from pyscript import document, when

grade_7 = {"Gray Seffen", "Monte Sory", "Pai Tonne", "Ja Vaskrip"}
grade_8 = {"Vies Cod", "Ei C.T.", "Obi Emsi", "C.S. Ess"}
grade_9 = {"John Computer", "Gray Naine", "Cody Ng", "Setto Peratures"}
grade_10 = {"Geet Hobb", "Eich Tiemel"}
master_members = grade_7 | grade_8 | grade_9 | grade_10


def show_members():
    sorted_names = sorted(master_members)

    member_list = "<br>".join(map(escape, sorted_names))

    total_members = len(master_members)

    document.getElementById("output").innerHTML = f"""
    <b>All members:</b><br>
    {member_list}<br>
    <b>Total members: {total_members}</b>
    """


@when("click", "#submit-btn")
def add_member(event):
    global master_members

    first_box = document.getElementById("first-name")
    last_box = document.getElementById("last-name")
    first_name = first_box.value
    last_name = last_box.value

    full_name = " ".join(f"{first_name} {last_name}".split()).title()

    new_member = {full_name} - {""}

    master_members = master_members | new_member

    first_box.value = ""
    last_box.value = ""
    show_members()


show_members()