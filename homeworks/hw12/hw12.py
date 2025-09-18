class Item:
    """
    Purpose:
    an object of this class represents an item that is being sold at a store

    Instance Variables:
    store: the store that is selling the item. (str)
    name: the name of the item. (str)
    price: the price of the item. (float)

    Methods:
    get_name(self): returns the name of the item
    set_name(self, name): sets the name of an item object
    lt(self, other): returns True if the Item object on the left has a
                         smaller price than the one on the right and False otherwise.
    str(self): returns the a string in this format
                    "<name> (<category>): $<price>"
    """

    def __init__(self, csv_string, store):
        self.store = store
        lst = csv_string.split(",")
        self.name = lst[0]
        self.price = float(lst[1])
        self.category = lst[2]

    def __str__(self):
        return f"{self.name} ({self.category}): ${self.price}"

    def __lt__(self, other):
        if self.price < other.price:
            return True
        else:
            return False

    def get_name(self):
        return self.name

    def set_name(self, name):
        self.name = name


if __name__ == "__main__":
    safety_pants = Item("Orange Safety Pants,34.66,Legs", "Sparkles")
    print(safety_pants.name)  # Orange Safety Pants
    print(safety_pants.price)  # 34.66
    print(type(safety_pants.price))  # <class 'float'>
    print(safety_pants.category)  # Legs
    print(safety_pants.store)  # Sparkles
    print(safety_pants)  # Orange Safety Pants (Legs): $34.66
    helm = Item("Iron Greathelm,20.23,Head", "Blacksmith")
    print(helm)  # Iron Greathelm (Head): $20.23
    print(safety_pants < helm)  # False
    print(helm < safety_pants)  # True


class Store:
    """
    Purpose:
    an object of this class represents a store that sells items.

    Instance variables:
    name: the name of the store.(str)
    items: a list of the items the store sells. (list)

    Methods:
    str(self): returns a string of the name of the store and lists all the
               items the store sells along with the respective price.
    """

    def __init__(self, name, filename):
        self.name = name
        self.items = []
        with open(filename, "r") as file:
            content = file.read()
            lst = content.split("\n")
            lst = lst[1:]
            for store in lst:
                if store:
                    self.items.append(Item(store, self.name))

    def __str__(self):
        out_put_string = ""
        out_put_string += f"{self.name}\n"
        for item in self.items:
            out_put_string += str(item) + "\n"

        return out_put_string


if __name__ == "__main__":
    print()
    store1 = Store("Sparkles", "sparkles.csv")
    print(store1.name)  # Sparkles
    print(
        store1.items
    )  # [<__main__.Item object at 0x039D42F8>, <__main__.Item object at 0x039D42C8>, <__main__.Item object at 0x039D41A8>, <__main__.Item object at 0x039D4448>, <__main__.Item object at 0x039D44A8>, <__main__.Item object at 0x039D44D8>]

    print()
    print(store1)
    # Sparkles
    # Pikachu Shirt (Torso): $34.85
    # Cyan Roller-Blades (Feet): $4.62
    # Orange Safety Pants (Legs): $34.66
    # Light-Up Sneakers (Feet): $31.89
    # Starry Blouse (Torso): $25.89
    # Bedazzled Monocle (Head): $11.37

    store2 = Store("Goth City", "gothcity.csv")
    print()
    print(store2)
    # Goth City
    # Black Leather Kilt (Legs): $32.54
    # Armored Trenchcoat (Torso): $17.84
    # Spiky Earrings (Head): $10.29
    # Batman Mask (Head): $6.56


def cheap_outfit(store_list):
    my_dict = {}

    head_lst = []
    torso_lst = []
    legs_lst = []
    feet_lst = []

    for store in store_list:
        for i in range(len(store.items)):
            if store.items[i].category == "Head":
                head_lst.append(store.items[i])
            elif store.items[i].category == "Torso":
                torso_lst.append(store.items[i])
            elif store.items[i].category == "Legs":
                legs_lst.append(store.items[i])
            elif store.items[i].category == "Feet":
                feet_lst.append(store.items[i])

    if len(head_lst) > 0:
        my_dict["Head"] = min(head_lst)
    if len(torso_lst) > 0:
        my_dict["Torso"] = min(torso_lst)
    if len(legs_lst) > 0:
        my_dict["Legs"] = min(legs_lst)
    if len(feet_lst) > 0:
        my_dict["Feet"] = min(feet_lst)

    return my_dict


if __name__ == "__main__":
    print()
    outfit1 = cheap_outfit([Store("Professional Wear", "professionalwear.csv")])
    print(
        outfit1
    )  # {'Head': <__main__.Item object at 0x03407310>, 'Torso': <__main__.Item object at 0x03407340>, 'Legs': <__main__.Item object at 0x03407250>, 'Feet': <__main__.Item object at 0x034071F0>}
    print()
    for key in outfit1:
        print(key, " - ", outfit1[key])
    # Head  -  White Tophat (Head): $15.33
    # Torso  -  Lab Coat (Torso): $10.22
    # Legs  -  Wool Leggings (Legs): $16.37
    # Feet  -  Rubber Boots (Feet): $20.91

    print()
    outfit2 = cheap_outfit(
        [Store("Blacksmith", "blacksmith.csv"), Store("Sparkles", "sparkles.csv")]
    )
    for key in outfit2:
        print(key, " - ", outfit2[key])
    # Head  -  Bedazzled Monocle (Head): $11.37
    # Torso  -  Bronze Cuirass (Torso): $24.13
    # Legs  -  Steel Battle-Skirt (Legs): $11.72
    # Feet  -  Cyan Roller-Blades (Feet): $4.62

    print()
    outfit3 = cheap_outfit(
        [
            Store("Sparkles", "sparkles.csv"),
            Store("Goth City", "gothcity.csv"),
            Store("Blacksmith", "blacksmith.csv"),
            Store("Professional Wear", "professionalwear.csv"),
        ]
    )
    for key in outfit3:
        print(key, " - ", outfit3[key])
    # Head  -  Batman Mask (Head): $6.56
    # Torso  -  Lab Coat (Torso): $10.22
    # Legs  -  Steel Battle-Skirt (Legs): $11.72
    # Feet  -  Cyan Roller-Blades (Feet): $4.62
