class Storage () : 
    def __init__(self):
        self.ram_data = []
    
    # UPDATE : to handle different types of data like img , text, url
    def add (self,item): 
        self.ram_data.append(item)
        print("Copied...")
        print(item)
    
    def get_data(self):
        return self.ram_data
        
    