class Product:
    def __init__(self, shortDesc, item_id, description, price, url, maxBid):
        self.item_name = shortDesc
        self.item_id = item_id
        self.description = description
        self.price = price
        self.url = url
        try:
            self.price = float(maxBid)
        except:
            self.price = 0.0
        self.isDefective = False
        self.isOutlier = False
        
    def display_info(self):
        print(f"Product Information:")
        print(f"----------------------")
        print(f"Name          : {self.item_name}")
        print(f"Item ID       : {self.item_id}")
        print(f"Sold for:     : SEK {self.price}")
        print(f"URL           : {self.url}")
        print(f"----------------------")

    def setOutlier(self):
        self.isOutlier = True