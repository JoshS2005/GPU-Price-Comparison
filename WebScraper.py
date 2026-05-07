
class Product:   #product class contains necessary information about each product
    def __init__(self,name=None,price=None,url=None) -> None:
        self.name = name
        self.price = price  
        self.url = url

class Searcher:   #parent class of the individual searcher classes for each website
    def __init__(self):
        self.products_found = []       #list of products found
        self.search_criteria = ""
        self.sort_order = 0      #0 = no specified order , 1 = low to high price , 2 = high to low price
    
    def set_search_criteria(self,criteria:str):
        self.search_criteria = criteria         #sets search criteria to value passed in
    
    def set_sort_order(self,order:int):
        self.sort_order = order        #sets sort criteria to value passed in
    
class Newegg_Searcher(Searcher):        #Searcher class for newegg.com
    def __init__(self):
        super().__init__()
    
    def search(self,driver):
        self.products_found = []
        if self.search_criteria == "":   #if no search criteria, no need to add search criteria to URL
            driver.get("https://www.newegg.com/global/uk-en/p/pl?N=101582767%204131&PageSize=96&Order="+str(self.sort_order))
        else:                                                            #puts search and sort criteria in the URL
            driver.get("https://www.newegg.com/global/uk-en/p/pl?N=101582767&SrchInDesc="+self.search_criteria+"&PageSize=96&Order="+str(self.sort_order))

        item_cells = driver.find_elements(by=By.CLASS_NAME,value="item-cell") #gets all item cells (products) on webpage
        for item in item_cells:   #for each product
            try:
                item.find_element(by=By.CLASS_NAME,value="item-promo") #checks if the cell has an actual product
                continue #if the cell does not contain a product, skip the cell
            except:
                pass
            a_tag = item.find_element(by=By.TAG_NAME,value="a")  #get <a> tag
            url = a_tag.get_attribute("href")   #get URL link from <a> tag (href attribute)
            price = item.find_element(by=By.CLASS_NAME,value="price-current") #get price
            name = item.find_element(by=By.CLASS_NAME,value="item-title") #get product name
            self.products_found.append(Product(name.text,price.text,url)) #add product object with details to list

class EbuyerSearcher(Searcher):       #searcher class for ebuyer.com
    def __init__(self):
        super().__init__() #calls parent class constructor

    def search(self,driver):
        self.products_found = []
        search_all_cheapest = self.sort_order == 1 and self.search_criteria == ""
        if not search_all_cheapest:
            sort_strings = ["","&sort=price+ascending","&sort=price+descending"] #sort strings to add to url based on sort criteria
            max_page_num = 10
        else:
            page_strings = ["Nvidia","AMD","Intel"]  #different manufacturer pages
            max_page_num = 3
        page_num = 1
        while page_num<=max_page_num: #for each page
            if not search_all_cheapest:
                driver.get("https://www.ebuyer.com/search?page="+str(page_num)+"&q="+str(self.search_criteria)+"+card"+sort_strings[self.sort_order])
            else:                                       #go to website
                driver.get("https://www.ebuyer.com/store/Components/cat/Graphics-Cards-"+str(page_strings[page_num-1])+"?sort=price+ascending")

            try:
                results_text = driver.find_element(by=By.CSS_SELECTOR,    #get element which shows number of results found
                    value="#main-content > div > div.holder > div.listing > div.filter-top > div > div.showing-container > strong").text
            except:
                results_text = driver.find_element(by=By.CSS_SELECTOR,
                    value="#search-results > div.filter-top > div > div.showing-container > strong").text

            try:
                results = int(results_text[-11:-8])         #find the integer part of the substring which is number of results found
            except ValueError:
                try:
                    results = int(results_text[-10:-8])
                except ValueError:                       #get integer total number of results
                    try:
                        results = int(results_text[-9])
                    except ValueError:
                        results = int(results_text[-8])
            pages = results//15     #15 results per page
            if pages < max_page_num:     
                max_page_num = pages   #makes the max number of pages the number of pages tht exist
            page_num += 1

            if pages == 0:    #if only one page
                num_items = (results % 15) + 1
            else:
                num_items = 16

            for x in range(1,num_items):
                try:
                    item = driver.find_element(by=By.CSS_SELECTOR,value="#list-view > div:nth-child("+str(x)+")")
                    a_tag = item.find_element(by=By.TAG_NAME,value="a")
                    url = a_tag.get_attribute("href")
                    price = item.find_elements(by=By.TAG_NAME,value="p")[1]
                    name = item.find_element(by=By.TAG_NAME,value="h3")
                except: continue
                self.products_found.append(Product(name.text,price.text,url))
    
class OverClockersSearcher(Searcher):
    def __init__(self):
        super().__init__()

    def search(self,driver):
        self.products_found = []   #products found list
        sort_strings = [
                        "",
                        "&sort=price_asc",
                        "&sort=price_desc",     #sort string which are added to URL to specify sort criteria
                        "&sortBy=production_ocuk_price_asc",
                        "&sortBy=production_ocuk_price_desc"
                        ]
        if self.search_criteria == "":  #if no specified search criteria, go to general GPU page
            driver.get(
                "https://www.overclockers.co.uk/pc-components/graphics-cards?page=1&pim_gpu_family_series%5B0%5D=RTX+40+Series&pim_gpu_family_series%5B1%5D=RX+7000+Series&pim_gpu_family_series%5B2%5D=RTX+30+Series&pim_gpu_family_series%5B3%5D=RX+6000+Series&pim_gpu_family_series%5B4%5D=Intel+ARC&pim_gpu_family_series%5B5%5D=NVIDIA+GeForce+GTX+Gaming&pim_gpu_family_series%5B6%5D=NVIDIA+Quadro&pim_gpu_family_series%5B7%5D=AMD+Radeon+RX+Gaming&pim_gpu_family_series%5B8%5D=NVIDIA+GeForce+GT+Multimedia&pim_gpu_family_series%5B9%5D=NVIDIA+GeForce+RTX+Gaming"
                +sort_strings[self.sort_order]                                                              #url
                )   #request webpage
        else:
            if self.sort_order == 1:    #sort in ascending order of price
                driver.get(
                    "https://www.overclockers.co.uk/?query="+self.search_criteria+"&page=1&category=PC%20Components~Graphics%20Cards"
                        +sort_strings[3]
                        )  #request webpage
            elif self.sort_order == 2:  #sort in descending order of price
                driver.get(
                    "https://www.overclockers.co.uk/?query="+self.search_criteria+"&page=1&category=PC%20Components~Graphics%20Cards"
                        +sort_strings[4]
                        )  #request webpage
            else:       #specified sort critiera but no sort criteria
                driver.get(
                    "https://www.overclockers.co.uk/?query="+self.search_criteria+"&page=1&category=PC%20Components~Graphics%20Cards"
                        ) #request webpage
        try:
            allowCookiesButton = driver.find_element(
                by=By.CSS_SELECTOR,value="#CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll"
                ).click()   #find cookies button and click it
        except Exception:
            pass
        
        if self.search_criteria == "":    #if no search crtieria
            num_items_element = WebDriverWait(driver, 15).until(
                expected_conditions.presence_of_element_located((
                    By.CSS_SELECTOR, "body > main > div.main-container > div.container.mb-4 > div > div.col-lg-9 > div:nth-child(7) > strong"
                    )))    #driver waits until element which shows number of items is found
        else:  #if specified search criteria
            num_items_element = WebDriverWait(driver, 15).until(
                expected_conditions.presence_of_element_located((
                    By.CSS_SELECTOR, "body > main > div.algolia-search-container.container.mb-4 > ck-algolia-search > div > div.col-lg-9.ms-auto > div.mb-3 > div > span > strong"
                    )))  #driver waits until element which shows number of items is found
            
        num_items = int(num_items_element.get_attribute("innerText"))    #get the total number of items found
        num_pages = (num_items // 40) + 1     #because 40 on each page
        for current_page in range(1,num_pages+1):    #for each page
            if current_page!=1:    #if not on first page
                if self.search_criteria == "": #if no search criteria
                    driver.get(
                        "https://www.overclockers.co.uk/pc-components/graphics-cards?page="+str(current_page)+"&pim_gpu_family_series%5B0%5D=RTX+40+Series&pim_gpu_family_series%5B1%5D=RX+7000+Series&pim_gpu_family_series%5B2%5D=RTX+30+Series&pim_gpu_family_series%5B3%5D=RX+6000+Series&pim_gpu_family_series%5B4%5D=Intel+ARC&pim_gpu_family_series%5B5%5D=NVIDIA+GeForce+GTX+Gaming&pim_gpu_family_series%5B6%5D=NVIDIA+Quadro&pim_gpu_family_series%5B7%5D=AMD+Radeon+RX+Gaming&pim_gpu_family_series%5B8%5D=NVIDIA+GeForce+GT+Multimedia&pim_gpu_family_series%5B9%5D=NVIDIA+GeForce+RTX+Gaming"
                               +sort_strings[self.sort_order]
                               ) #go to next page
                else:   #if on first page
                    if self.sort_order == 1: #sort by price in ascending order
                        driver.get(
                            "https://www.overclockers.co.uk/?query="+self.search_criteria+"&page="+str(current_page)+"&category=PC%20Components~Graphics%20Cards"
                            +sort_strings[3]
                            ) #go to next page
                    elif self.sort_order == 2:    #sort by price in descending order
                        driver.get(
                            "https://www.overclockers.co.uk/?query="+self.search_criteria+"&page="+str(current_page)+"&category=PC%20Components~Graphics%20Cards"
                            +sort_strings[4]
                            ) #go to next page
                    else: #no specific sort criteria
                        driver.get(
                        "https://www.overclockers.co.uk/?query="+self.search_criteria+"&page="+str(current_page)+"&category=PC%20Components~Graphics%20Cards"
                        ) #go to next page
            if current_page == num_pages:  #if last page
                items_on_page = num_items % 40
                if items_on_page == 0:              #get number of items on last page
                    items_on_page = 40
            else:
                items_on_page = 40
            for x in range(items_on_page): #for each item on the page
                try:
                    if self.search_criteria == "":  #if no specific search criteria
                        try:     #general graphics card webpage
                            price_element = driver.find_element(                                #CSS Selectors
                                by=By.CSS_SELECTOR,value="body > main > div.main-container > div.container.mb-4 > div > div.col-lg-9 > div.row--listing-wrapper > div > div:nth-child("
                                +str(x+1)+") > ck-product-box > div > div:nth-child(3) > div:nth-child(1) > span.price.price--sale-colored.h4.mb-0.mt-2.d-inline-block > span"
                                )
                        except Exception:
                            price_element = driver.find_element(                             #CSS Selectors
                                by=By.CSS_SELECTOR,value="body > main > div.main-container > div.container.mb-4 > div > div.col-lg-9 > div.row--listing-wrapper > div > div:nth-child("
                                +str(x+1)+") > ck-product-box > div > div:nth-child(3) > div:nth-child(1) > span.price.price--sale-colored.h4.mb-0.mt-2.d-inline-block > span:nth-child(2)"
                                )                   
                        h6 = driver.find_element(                                               #CSS Selectors
                            by=By.CSS_SELECTOR,value="body > main > div.main-container > div.container.mb-4 > div > div.col-lg-9 > div.row--listing-wrapper > div > div:nth-child("
                            +str(x+1)+") > ck-product-box > div > div.col.position-relative > h6"
                            )
                    else:     #search results webpage
                        try:
                            price_element = driver.find_element(                                    #CSS Selectors
                                by=By.CSS_SELECTOR,value="body > main > div.algolia-search-container.container.mb-4 > ck-algolia-search > div > div.col-lg-9.ms-auto > div.row--listing-wrapper > div > div:nth-child("
                                +str(x+1)+") > article > div.row > div:nth-child(3) > span.price.price--sale-colored.h4.mb-0.mt-2.d-inline-block > span:nth-child(2)"
                                )
                        except Exception:
                            price_element = driver.find_element(                                #CSS Selectors
                                by=By.CSS_SELECTOR,value="body > main > div.algolia-search-container.container.mb-4 > ck-algolia-search > div > div.col-lg-9.ms-auto > div.row--listing-wrapper > div > div:nth-child("
                                +str(x+1)+") > article > div.row > div:nth-child(3) > span.price.price--sale-colored.h4.mb-0.mt-2.d-inline-block > span"
                                )                         
                        h6 = driver.find_element(                                               #CSS Selectors
                            by=By.CSS_SELECTOR,value="body > main > div.algolia-search-container.container.mb-4 > ck-algolia-search > div > div.col-lg-9.ms-auto > div.row--listing-wrapper > div > div:nth-child("
                            +str(x+1)+") > article > div.row > div.col.position-relative > h6"
                            )
                except Exception:                                                   
                    continue #skip item and go to next iteration
                a_tag = h6.find_element(by=By.TAG_NAME,value="a") #get <a> tag inside <h6> tag
                price = price_element.get_attribute("innerText")  #get the price text from price element
                url = a_tag.get_attribute("href")   #get URL from href attribute of <a> tag
                name = h6.text    #get name of product
                self.products_found.append(Product(name,price,url)) #instantiate product object with detail and add to list

class WebScraper: #initialises web scraping fundtionality and controls searcher objects for all websites
    def __init__(self) -> None:
        options = webdriver.ChromeOptions() #initialises web scraping functionality from selenium library
        #options.add_argument("--headless=new")  
        path = Service(r"C:\Program Files (x86)\chromedriver.exe")    #local path to chromedriver
        self.driver = webdriver.Chrome(service=path,options=options)#enables google chromedriver interaction
        self.valid_products = []     #this list will include all products found from all websites
        self.searchers = [Newegg_Searcher(),EbuyerSearcher(),OverClockersSearcher()]   #list of all searcher objects
    
    def stop(self):
        self.driver.quit()     #stops using chromedriver. will be called on program end

    def search_websites(self,sort_order,search_criteria=""): #search all websites based on criteria
        all_products_found = []
        for searcher in self.searchers:    #for each website
            searcher.set_search_criteria(search_criteria)   #set the searcher object's search criteria
            searcher.set_sort_order(sort_order)     #set the searcher object's sort criteria
            searcher.search(self.driver) #call the search method to search for products on website
            all_products_found += searcher.products_found #concatenate list to all products found
        self.valid_products = self.filter_products(all_products_found,search_criteria) 
        self.get_price_values() 
        self.valid_products = self.sort_all_products(sort_order) #call the sort method to sort the list of all products found

    def filter_products(self,all_products_found,search_criteria):#ensures products foud are within search criteria
        if search_criteria == "":  #if no search criteria, accept all products
            return all_products_found
        else:
            valid_products = [] #new list which will contain valid products
            for product in all_products_found:
                if search_criteria in product.name: #if product name contains search criteria
                    valid_products.append(product) #add to valid products
            return valid_products

    def get_price_values(self): #converts price string to floating-point value
        i = 0  #products list index
        while i < len(self.valid_products):  #for each item in list
            price_text = self.valid_products[i].price  #get price string
            price_value_string = ""  
            for char in price_text: #for each character in the price string
                if char.isdigit() or ((char == ".") and not("." in price_value_string)):
                    #only allows numerical characters and allows 1 decimal point
                    price_value_string += char
            if price_value_string != "" and price_value_string != ".":#if not all letters
                self.valid_products[i].price = float(price_value_string)
                #convert price value string to float
                i += 1 #next item
            else: #if no numbers in price, remove product from list
                self.valid_products.pop(i)

    def sort_all_products(self,sort_order):
        if sort_order != 0:  #merge sort only runs if specified sort order
            return self.product_merge_sort(self.valid_products,sort_order)
        else:
            return self.valid_products

    def product_merge_sort(self,products,sort_order): 
        length = len(products)
        if length > 1:     #splits list until each element is separated
            sublist1 = products[:length//2]      #left half
            sublist2 = products[length//2:]      #right half

            self.product_merge_sort(sublist1,sort_order)       #recursive call for each sublist
            self.product_merge_sort(sublist2,sort_order)

            i = 0
            j=0
            k=0
            while i < len(sublist1) and j < len(sublist2):
                if sort_order == 1: #if sorting in ascending order
                    if sublist1[i].price < sublist2[j].price:  #comparison
                        products[k] = sublist1[i]   
                        i += 1
                    else:
                        products[k] = sublist2[j]
                        j += 1
                    k += 1
                elif sort_order == 2:   #of sorting in descending order
                    if sublist1[i].price > sublist2[j].price:  #comparison
                        products[k] = sublist1[i]   
                        i += 1
                    else:
                        products[k] = sublist2[j]
                        j += 1
                    k += 1
            while i < len(sublist1):      #puts list back together
                products[k] = sublist1[i]
                i += 1
                k += 1
            while j < len(sublist2):
                products[k] = sublist2[j]
                j += 1
                k += 1
        return products

    def refresh_watchlist(self,user): #method gets latest price of products from URL of each product
        watchlist = user.get_watchlist()  #get user's watchlist
        for product in watchlist: #for each product in watchlist
            self.driver.get(product.url) #go to product's URL
            if "newegg.com" in product.url: #if from newegg.com
                price_tag = self.driver.find_element(by=By.CLASS_NAME,value="price-current")
                new_price = price_tag.get_attribute("innerText")
                product.price = new_price
            elif "ebuyer.com" in product.url:   #if from ebuyer.com
                price_tag = self.driver.find_element(by=By.CLASS_NAME,value="price")
                new_price = price_tag.get_attribute("innerText")
                product.price = new_price
            elif "overclockers.co.uk" in product.url: #if from overclockers.co.uk
                price_tag = self.driver.find_element(by=By.CLASS_NAME,value="price__amount ")
                new_price = price_tag.get_attribute("innerText")
                product.price = new_price
        i = 0  #watchlist index
        while i < len(watchlist):  #for each item in list
            price_text = watchlist[i].price  #get price string
            price_value_string = ""  
            for char in price_text: #for each character in the price string
                if char.isdigit() or ((char == ".") and not("." in price_value_string)):
                    #only allows numerical characters and allows 1 decimal point
                    price_value_string += char
            if price_value_string != "" and price_value_string != ".":#if not all letters
                watchlist[i].price = float(price_value_string)
                #convert price value string to float
                i += 1 #next item
            else: #if no numbers in price, remove product from watchlist
                user.remove_from_watchlist(watchlist[i])


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service      
from selenium.webdriver.support.wait import WebDriverWait   
from selenium.webdriver.support import expected_conditions 

#products = search_newegg() + search_ebuyer() + search_ccl()

#0 = no order
#1 = low to high price
#2 = high to low price

if __name__ == "__main__":
    
    WEBSCRAPER = WebScraper()
    WEBSCRAPER.search_websites(1,"")
            #search_websites(sort_order,search_criteria)

    for product in WEBSCRAPER.valid_products:
        print(product.name)
        print(product.price)
        print(product.url)
        print()

    WEBSCRAPER.stop()

#ctl32_complexproductlist_rptProducts_productItem_14_priceBox_14_pnlPriceText_14

#pnlProductList > div.productListingContainerOuter > div.productListContainer.pt-3 > div:nth-child(1)
#pnlProductList > div.productListingContainerOuter > div.productListContainer.pt-3 > div:nth-child(2)

#ctl32_complexproductlist_rptProducts_productItem_0_priceBox_0_pnlPriceText_0 > p
#ctl32_complexproductlist_rptProducts_productItem_1_priceBox_1_pnlPriceText_1 > p


#ctl32_complexproductlist_rptProducts_productItem_14_priceBox_14_pnlPriceText_14 > p


#main-content > div > div.holder > div.listing > div.filter-top > div > div.showing-container > strong

#search-results > div.filter-top > div > div.showing-container > strong


#list-view > div:nth-child(1)

##list-view > div:nth-child(1) > div.listing-price > div.inc-vat > p


#body > main > div.main-container > div.bg-white.pb-4.mb-4 > div:nth-child(2) > div > ck-product-cta-box > div > div:nth-child(4) > span.price.price--pdp.price--sale-colored.price--sale-order-flip.h2.d-inline-block.mb-0.js-ck-product-cta-box-price > span

##list-view > div:nth-child(15)




#app > div.page-content > div > div > div > div.row-side > div.product-buy-box.is-product-blackfriday-first > div.product-pane > div > div.price-tax > div.price-current > strong

#app > div.page-content > div > div > div > div.row-side > div.product-buy-box.is-product-blackfriday-first > div.product-pane > div > div.price-tax > div.price-current > strong














