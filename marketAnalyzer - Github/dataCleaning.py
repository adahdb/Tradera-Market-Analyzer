import xml.etree.cElementTree as ET
from ProductClass import Product

def process_xml(response):
    print("Processing Tradera XML Data...")
    root = ET.fromstring(response.text)
    namespaces = {'tradera': 'http://api.tradera.com'}

    items_xml = root.findall(".//tradera:Items", namespaces)
    
    products = []
    prices = []
    buffer = 0.10

    # --- STEP 1: COLLECT ALL PRODUCTS ---
    for item in items_xml:
        shortDesc = item.find("tradera:ShortDescription", namespaces)
        item_id = item.find("tradera:Id", namespaces)
        description = item.find("tradera:LongDescription", namespaces)
        price = item.find("tradera:BuyItNowPrice", namespaces)
        url = item.find("tradera:ItemUrl", namespaces)
        maxBid = item.find("tradera:MaxBid", namespaces)

        # Text extraction
        shortDesc_text = shortDesc.text if shortDesc is not None else "No description"
        item_id_text = item_id.text if item_id is not None else "No ID"
        description_text = description.text if description is not None else "No description"
        price_text = price.text if price is not None else "0"
        url_text = url.text if url is not None else "No URL"
        maxBid_text = maxBid.text if maxBid is not None else "0"

        # Create Product object 
        p = Product(shortDesc_text, item_id_text, description_text, price_text, url_text, maxBid_text)
        
        products.append(p)
        if p.price > 0:
            prices.append(p.price)

    # --- STEP 2: CALCULATE MEDIAN ---
    if not prices:
        print("No valid price data found.")
        return

    prices.sort()
    priceLength = len(prices)

    if priceLength % 2 == 1:
        median = prices[priceLength // 2]
    else:
        middle1 = prices[priceLength // 2 - 1]
        middle2 = prices[priceLength // 2]
        median = (middle1 + middle2) / 2
    
    lower_bound = median * (1 - buffer)
    upper_bound = median * (1 + buffer)

    # --- STEP 3: TAG OUTLIERS AND CALCULATE CLEAN AVERAGE ---
    validProducts = []
    total_valid_price = 0

    for p in products:
        if p.price < lower_bound or p.price > upper_bound:
            p.isOutlier = True
        else:
            p.isOutlier = False
            validProducts.append(p)
            total_valid_price += p.price

    # Calculate final clean average
    averagePrice = 0
    if len(validProducts) > 0:
        averagePrice = total_valid_price / len(validProducts)

    # --- STEP 4: DISPLAY RESULTS ---
    for product in products:
        product.display_info()

    print("\n" + "="*40)
    print(f"MARKET ANALYSIS RESULTS")
    print(f"="*40)
    
    total_items_element = root.find(".//tradera:TotalNumberOfItems", namespaces)
    if total_items_element is not None:
        print(f"Total Items Found: {total_items_element.text}")
    
    print(f"Median Price:      SEK {median:.2f}")
    print(f"Accepted Range:    SEK {lower_bound:.2f} - {upper_bound:.2f}")
    print(f"Clean Average:     SEK {averagePrice:.2f}")
    print(f"Items in Range:    {len(validProducts)}")
    print("="*40)

    print(f"VALID PRODUCTS")
    print(f"="*40)
    for product in validProducts:
        product.display_info()