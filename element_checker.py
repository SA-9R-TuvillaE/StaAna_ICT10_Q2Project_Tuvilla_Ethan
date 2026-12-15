from html import escape

from pyscript import document

NON_METALS = {
    "H": ("Hydrogen - the element of the kingdom's waters", 1, 1.008),
    "He": ("Helium - from where the balloons rise", 2, 4.003),
    "C": ("Carbon - what life requireth to begin", 6, 12.011),
    "N": ("Nitrogen", 7, 14.007),
    "O": ("Oxygen - thou needeth this for survival", 8, 15.999),
    "F": (
        "Fluorine - what the nobles requireth for their shining pearls",
        9,
        18.998,
    ),
    "Ne": ("Neon", 10, 20.180),
    "P": ("Phosphorus", 15, 30.974),
    "S": ("Sulfur", 16, 32.06),
    "Cl": (
        "Chlorine - the deadly weapon of the rivaling kingdom",
        17,
        35.45,
    ),
    "Ar": ("Argon", 18, 39.948),
    "Se": ("Selenium", 34, 78.971),
    "Br": ("Bromine", 35, 79.904),
    "Kr": ("Krypton", 36, 83.798),
    "I": ("Iodine", 53, 126.904),
    "Xe": ("Xenon", 54, 131.293),
    "Rn": ("Radon", 86, 222),
}


def element_checker(event):
    result_box = document.getElementById("result")
    result_box.innerHTML = ""
    symbol = document.getElementById("element_name").value.strip().capitalize()

    if symbol == "":
        result_box.innerHTML = "Please enter an element symbol."
        return

    details = NON_METALS.get(symbol)
    if details is None:
        result_box.innerHTML = (
            f"Thou element, <b>{escape(symbol)}</b>, "
            "is not inscribed on the scroll of non-metals."
        )
        return

    name, atomic_number, atomic_mass = details

    result_box.innerHTML = f"""
    <b>Symbol:</b> {symbol}<br>
    <b>Element:</b> {name}<br>
    <b>Atomic Number:</b> {atomic_number}<br>
    <b>Atomic Mass:</b> {atomic_mass}<br>
    """
