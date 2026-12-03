class Address:
    def __init__(self, index, city, street, house, apartments):
        self.index = index
        self.city = city
        self.street = street
        self.house = house
        self.apartments = apartments


class Mailing:
    def __init__(self, address_to=Address(index=0, city="", street="", house="", apartments=""),
                 address_from=Address(index=0, city="", street="", house="", apartments=""), cost=0, track=""):
        self.address_to = address_to
        self.address_from = address_from
        self.cost = cost
        self.track = track
