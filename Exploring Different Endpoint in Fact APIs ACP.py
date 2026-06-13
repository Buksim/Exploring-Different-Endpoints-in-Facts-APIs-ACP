# main.py

import requests

# =========================
# GET RANDOM FACT
# =========================

def Get_Fact(Category):

    URL = f"https://uselessfacts.jsph.pl/api/v2/facts/{Category}"

    try:

        Response = requests.get(URL)

        Data = Response.json()

        return Data["text"]

    except:

        return "Could not fetch fact."

# =========================
# MAIN PROGRAM
# =========================

def Main():

    print("🎲 Random Useless Facts")

    print("\nCategories:")
    print("1. random")
    print("2. today")

    Choice = input("\nChoose Category: ")

    if Choice == "1":

        Category = "random"

    elif Choice == "2":

        Category = "today"

    else:

        print("Invalid Choice")
        return

    Fact = Get_Fact(Category)

    print("\n📖 Fact:")
    print(Fact)

if __name__ == "__main__":

    Main()