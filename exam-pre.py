class Product:
    def __init__(self,pid,name,qnt,pr):
        self.product_id=pr
        self.name=name
        self.quantity=qnt
        self.price=pr
        self.next=None
        
class ProductList:
    def __init__(self):
        self.head=None
    
    def add_product(self, pid, name, qnt,pr):
        newnode=Product(pid,name,qnt,pr)
        if self.head is None:
            self.head=newnode
        else:
            temp=self.head
            while temp.next is not None:
                temp = temp.next
            temp.next = newnode
        print("Product added.")
        
    def search(self, pid):
        temp=self.head
        while temp is not None:
            if temp.pid==pid:
                return temp
            temp=temp.next
        return None
    
    def update(self, pid, new_qnt):
        node = self.search(pid)
        if node is None:
            print("product is not found")
        else:
            node.qnt=new_qnt
            print("Quantity updated")
    
    def delete(self, pid):
        if self.head is None:
            self.head=self.head.pid
            print("product deleted")
            return 
        prev = self.head
        curr = self.head.next
        while curr is not None:
            if curr.pid == pid:
                prev.next = curr.next
                print("product deleted")
                return 
            prev=curr
            curr=curr.next
        print("Product not found.")
    def display_all(self):        
        if self.head is None:            
            print('No products available.')            
            return        
        print('ID      Name      Qty   Price')        
        temp = self.head        
        while temp is not None:            
            print(f'{temp.pid:<8}{temp.name:<10}{temp.qty:<6}{temp.price}')            
            temp = temp.next
    def highest_price(self):       
        if self.head is None:           
            print('No products available.')           
            return       
        max_node = self.head       
        temp = self.head.next        
        while temp is not None:          
            if temp.price > max_node.price:           
                max_node = temp           
            temp = temp.next       
        print(f'Highest price: {max_node.name} (ID {max_node.pid}) - Rs. {max_node.price}')
    
    def low_stock(self, limit):       
        found = False      
        temp = self.head       
        while temp is not None:           
            if temp.qty < limit:                
                print(f'{temp.pid:<8}{temp.name:<10}{temp.qty}') 
                found = True 
            temp = temp.next 
        if not found:
            print('No product below the limit.')
    
store = ProductList() 
store.add_product(101, 'Rice', 50, 60) 
store.add_product(102, 'Sugar', 8, 45) 
store.add_product(103, 'Oil', 5, 150) 
store.add_product(104, 'Salt', 30, 20) 
store.display_all() 
node = store.search_product(102) 
print('Found:', node.name, node.qty) 

store.update_quantity(102, 40)
store.delete_product(104)
store.display_all()
store.highest_price() 
print('Products below 10:') 
store.low_stock(10)