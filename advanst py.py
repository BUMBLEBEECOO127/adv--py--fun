item=["pencil","eraser","notebook","pen","marker"]
stockcount=[100,50,200,150,75]
inventory={item: count for item, count in zip(item, stockcount)}
print("full inventory:",inventory)
in_stock_items=[item for item, count in inventory.items() if count > 0]
print("in stock items:",in_stock_items)