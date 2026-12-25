class Product:

    def __init__(self, productID, productName, price, quality: int, startupID):
        self.productID = productID
        self.productName = productName 
        self.price = price
        self.quality = quality
        self.startupID = startupID

    def __str__(self):
        return f"{self.productID} | {self.productName} | {self.price} |{self.startupID}"