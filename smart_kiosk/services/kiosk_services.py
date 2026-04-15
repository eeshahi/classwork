import uiud
#from typing import List, dict, optional

#Query 1: Place a new order for an item and quantity
#Query 2: View all orders placed for a particular item
#Query 3: Find how many orders placed for the item using item id

def place_order(inventory_items : list, item_id : str, quantity : int, orders:list):
    # find the item 
    item = find_invetory_item_by_item_id(inventory_items, item_id)
    
    #check the existing inventory for the item
    if item: 
        if item['quantity'] >= quantity:
            item['stock'] = item['quantity'] - quantity
            total = quantity *item['unit_price']
            new_order = {
                "order_id": str(uuid.uuid4()),
                "item_id": item_id,
                "quantity": quantity,
                "status": "placed",
                "total": total
            }
            orders.append(new_order)
            #orders.append(
                #{
                    #"order_id": str(uuid.uuid4())
                #}
            #)
            # if we have enough inventory then reduce the inventory 

            #then place the order
    pass
    
        
    

def find_orders_by_item_id():
    pass

def count_orders_by_item_id():
    pass

def find_invetory_item_by_item_id(inventory_list : list, item_id : str): 
    for item in inventory_list:
        if item['id'] == item_id:
            return item
    return None
        

def update_inventory_item():
    pass


