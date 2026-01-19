import requests
import dataCleaning

# --- CONSTANTS ---
appid = 000000
appKey = "insert appkey"
traderaUrl = "insert url"
headers = {
    "Content-Type": "text/xml; charset=utf-8",
    "SOAPAction": "http://api.tradera.com/SearchAdvanced"
}

# Categories to Search in
gpuCategoryID = 120303 
iphoneCategoryID = 340186
ipadCategoryID = 342496
airpodsCategoryID = 1001232

print("=== Tradera Market Analyzer ===")

while True:
    search_query = input("\nEnter product (e.g., 'iphone 12 -13 -pro') or 'exit': ").strip()
    
    if search_query.lower() in ['exit', 'quit', 'q']:
        break

    # --- LOGIC TO CONSTRUCT THE SEARCH STRING ---
    # words that have "-" before counts as "negative" and those without as "positive" 
    words = search_query.split()
    positive_words = [w for w in words if not w.startswith("-")]
    negative_words = [w for w in words if w.startswith("-")]

    # positive words will be included inside "" while  words with a "-" will be left outside 
    safe_query = f'"{ " ".join(positive_words) }"' 
    if negative_words:
        safe_query += " " + " ".join(negative_words)
    
    # --- CATEGORY SELECTION ---
    print("\nChoose a Category:")
    print("[1] iPhones")
    print("[2] GPUs")
    print("[3] Ipad")
    print("[4] AirPods")
    print("[Any Key] Search All")
    category_choice = input("Choice: ")

    if category_choice == "1":
        search_category = iphoneCategoryID
    elif category_choice == "2":
        search_category = gpuCategoryID  
    elif category_choice == "3":
        search_category = ipadCategoryID
    elif category_choice == "4":
        search_category = airpodsCategoryID
    else:
        search_category = 0

    #  safe_query = f'"{search_query}"' (This was overwriting your logic!)
    
    print(f"\nSearching for: {safe_query} in Category: {search_category}...")

    soap_body = f"""<?xml version="1.0" encoding="utf-8"?>
<soap:Envelope xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
  <soap:Header>
    <AuthenticationHeader xmlns="http://api.tradera.com">
      <AppId>{appid}</AppId>
      <AppKey>{appKey}</AppKey>
    </AuthenticationHeader>
  </soap:Header>
  <soap:Body>
    <SearchAdvanced xmlns="http://api.tradera.com">
      <request>
        <SearchWords>{safe_query}</SearchWords>
        <CategoryId>{search_category}</CategoryId>
        <SearchInDescription>false</SearchInDescription>
        <Mode>And</Mode>
        <OrderBy>EndDateDescending</OrderBy> 
        <ItemStatus>Ended</ItemStatus>
        <ItemType>All</ItemType>
        <ItemsPerPage>500</ItemsPerPage>
        <PageNumber>1</PageNumber>
      </request>
    </SearchAdvanced>
  </soap:Body>
</soap:Envelope>"""

    try:
        r = requests.post(traderaUrl, data=soap_body, headers=headers)

        if r.status_code == 200:
            print("Request successful! Sending to cleaner...")
            # Pass result (r) to extract useful data
            dataCleaning.process_xml(r)
        else:
            print(f"Error {r.status_code}: {r.text}")
            
    except Exception as e:
        print(f"An error occurred: {e}")

    print("\n" + "="*40)