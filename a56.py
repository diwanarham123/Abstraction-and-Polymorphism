class India():
    def capital(self):
        print("New Delhi is capital of India.")

    def language(self):
        print("Hindi is most widely spoken language in India")

    def type(self):
        print("India is a developing country")


class USA():
    def capital(self):
        print("Washington Dc is capital of USA")
    
    def language(self):
        print("english is most widely spoken language in USA" )
    
    def type(self):
        print("USA is a developed country")

obj_ind = India()
obj_usa = USA()

for country in (obj_ind, obj_usa):
    country.capital()
    country.language()
    country.type()