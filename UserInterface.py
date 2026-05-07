from PyQt5 import QtCore, QtGui, QtWidgets #import GUI library modules
import sys
from WebScraper import Product  #import Product Class from WEBSCRAPER module
import webbrowser 
from selenium import common
from Database import User

class UserInterface:   #parent class of all UI displays
    def __init__(self, ParentWindow, WEBSCRAPER, DATABASE) -> None:
        self.ParentWindow = ParentWindow #parent window object
        self.WEBSCRAPER = WEBSCRAPER #webscraper module functionality
        self.DATABASE = DATABASE #to access database operations
        self.setupUI() #puts UI elements on screen

    def setupUI(self): #part of UI setup which executes for all UI displays
        self.centralwidget = QtWidgets.QWidget(self.ParentWindow.MainWindow) #UI widget which all UI elements are displayed on
        self.centralwidget.setObjectName("centralwidget")
        self.ParentWindow.MainWindow.setCentralWidget(self.centralwidget)
        self.translate = QtCore.QCoreApplication.translate #translate method

    def set_all_text(self): #sets text of each UI element
        self.ParentWindow.MainWindow.setWindowTitle(self.translate("MainWindow", "GPU Price Comparison Program"))

class Window: #defines the GUI window which the user interfaces will be displayed on
    def __init__(self,WEBSCRAPER,DATABASE) -> None:
        self.app = QtWidgets.QApplication(sys.argv)
        self.MainWindow = QtWidgets.QMainWindow() #creates window
        self.MainWindow.showMaximized() #window is maximised
        self.MainWindow.setObjectName("MainWindow")
        self.MainWindow.resize(1920, 1080) #window dimensions
        self.CurrentUI = LoginUI(self,WEBSCRAPER,DATABASE) #first UI to be displayed
        self.MainWindow.show() #show window
        sys.exit(self.app.exec_())  #program ends when window is exited

class GPUSearchUI(UserInterface): #GPU search User Interface
    def __init__(self,ParentWindow,WEBSCRAPER,DATABASE,USER) -> None:
        self.USER = USER
        super().__init__(ParentWindow,WEBSCRAPER,DATABASE)

    def setupUI(self): #defines elements that make up user interface
        super().setupUI() #runs parent class setup method

        #defines title label
        self.GPUSearchlabel = QtWidgets.QLabel(self.centralwidget)  #defines label
        self.GPUSearchlabel.setGeometry(QtCore.QRect(90, 24, 303, 97)) #dimensions and position

        #first item in results list
        self.item1NameLabel = QtWidgets.QLabel(self.centralwidget) #defines label
        self.item1NameLabel.setGeometry(QtCore.QRect(120, 424, 1083, 38))#dimensions and position
        self.item1Button = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.item1Button.setGeometry(QtCore.QRect(1590, 424, 243, 50))#dimensions and position
        self.item1WatchlistButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.item1WatchlistButton.setGeometry(QtCore.QRect(1590, 470, 243, 50))#dimensions and position
        self.item1URLLabel = QtWidgets.QLabel(self.centralwidget) #defines label
        self.item1URLLabel.setGeometry(QtCore.QRect(120, 472, 1083, 38))#dimensions and position
        self.item1PriceLabel = QtWidgets.QLabel(self.centralwidget) #defines label
        self.item1PriceLabel.setGeometry(QtCore.QRect(1260, 448, 243, 38))#dimensions and position

        #second item in results list
        self.item2URLLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.item2URLLabel.setGeometry(QtCore.QRect(120, 613, 1083, 38))#dimensions and position
        self.item2NameLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.item2NameLabel.setGeometry(QtCore.QRect(120, 567, 1083, 38))#dimensions and position
        self.item2PriceLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.item2PriceLabel.setGeometry(QtCore.QRect(1260, 590, 243, 38))#dimensions and position
        self.item2Button = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.item2Button.setGeometry(QtCore.QRect(1590, 567, 243, 50))#dimensions and position
        self.item2WatchlistButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.item2WatchlistButton.setGeometry(QtCore.QRect(1590, 613, 243, 50))#dimensions and position

        #third item in results list
        self.item3URLLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.item3URLLabel.setGeometry(QtCore.QRect(120, 755, 1083, 38))#dimensions and position
        self.item3NameLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.item3NameLabel.setGeometry(QtCore.QRect(120, 707, 1083, 38))#dimensions and position
        self.item3PriceLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.item3PriceLabel.setGeometry(QtCore.QRect(1260, 731, 243, 38))#dimensions and position
        self.item3Button = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.item3Button.setGeometry(QtCore.QRect(1590, 707, 243, 50))#dimensions and position
        self.item3WatchlistButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.item3WatchlistButton.setGeometry(QtCore.QRect(1590, 753, 243, 50))#dimensions and position

        #fourth item in results list
        self.item4URLLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.item4URLLabel.setGeometry(QtCore.QRect(120, 896, 1083, 38))#dimensions and position
        self.item4NameLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.item4NameLabel.setGeometry(QtCore.QRect(120, 849, 1083, 38))#dimensions and position
        self.item4PriceLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.item4PriceLabel.setGeometry(QtCore.QRect(1260, 872, 243, 38))#dimensions and position
        self.item4Button = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.item4Button.setGeometry(QtCore.QRect(1590, 849, 243, 50))#dimensions and position
        self.item4WatchlistButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.item4WatchlistButton.setGeometry(QtCore.QRect(1590, 895, 243, 50))#dimensions and position

        self.page_number = 1   #sets results page number to 1 initially

        self.PreviousPageButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.PreviousPageButton.setGeometry(QtCore.QRect(120, 283, 123, 97))#dimensions and position
        self.PreviousPageButton.clicked.connect(lambda: self.display_products(self.WEBSCRAPER.valid_products,self.page_number-1))

        self.NextPageButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.NextPageButton.setGeometry(QtCore.QRect(240, 283, 123, 97))#dimensions and position
        self.NextPageButton.clicked.connect(lambda: self.display_products(self.WEBSCRAPER.valid_products,self.page_number+1))

        self.ManufacturerComboBox = QtWidgets.QComboBox(self.centralwidget)#defines combobox
        self.ManufacturerComboBox.setGeometry(QtCore.QRect(270, 165, 303, 52))#dimensions and position
        manufacturers = ["Any","Nvidia","AMD","Intel"] #manufacturer comboxbox options
        self.ManufacturerComboBox.addItems(manufacturers)#add options from manufacturers list to combobox
        self.ManufacturerComboBox.currentIndexChanged[int].connect(self.ManufacturerOptionChanged) 
        #the method "manufacturerOptionChanged" is called when the combo box option is changed

        self.AnyModels = ["Any"] #models combo box options if "Any" is selected in manufacturer combo box
        self.NvidiaModels = ["Any","GEFORCE RTX 4090","GEFORCE RTX 4080","GEFORCE RTX 4070","GEFORCE RTX 4060",
                             "GEFORCE RTX 3090","GEFORCE RTX 3080","GEFORCE RTX 3070","GEFORCE RTX 3060","GEFORCE RTX 3050",
                             "GEFORCE RTX 2080","GEFORCE RTX 2070","GEFORCE RTX 2060","GEFORCE GTX SERIES","QUADRO SERIES",
                             "GEFORCE GT SERIES"]#models combo box options if "Nvidia" is selected in manufacturer combo box
        self.AMDModels = ["Any","RADEON RX 7900","RADEON RX 7800","RADEON RX 7700","RADEON RX 7600","RADEON RX 6950","RADEON RX 6900",
                          "RADEON RX 6800","RADEON RX 6700","RADEON RX 6750","RADEON RX 6600","RADEON RX 6500","RADEON RX 6400",
                          "RX 5000 SERIES and RX 500 SERIES"]#models combo box options if "AMD" is selected in manufacturer combo box
        self.IntelModels = ["Any","ARC A770", "ARC A750","ARC A580","ARC A380","ARC A310"]
                            #models combo box options if "Intel" is selected in manufacturer combo box

        self.ModelComboBox = QtWidgets.QComboBox(self.centralwidget)#defines combobox
        self.ModelComboBox.setGeometry(QtCore.QRect(690, 165, 340, 52))#dimensions and position
        self.ModelComboBox.addItems(self.AnyModels)#initially "Any" is selected so only option in models initially is "Any"


        self.sort_options = ["No Specific Sort Criterion","Lowest to Highest Price","Highest to Lowest Price"]
                            #options in sort by combo box
        self.SortByComboBox = QtWidgets.QComboBox(self.centralwidget)#defines combobox
        self.SortByComboBox.setGeometry(QtCore.QRect(1110, 165, 303, 52))#dimensions and position
        self.SortByComboBox.addItems(self.sort_options) #add sort options to combo box options

        #search button
        self.SearchButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.SearchButton.setGeometry(QtCore.QRect(1500, 141, 303, 97))#dimensions and position
        self.SearchButton.clicked.connect(self.SearchButtonClicked)

        #label above manufacturer combo box
        self.SelectManufacturerLabel = QtWidgets.QLabel(self.centralwidget)#define label
        self.SelectManufacturerLabel.setGeometry(QtCore.QRect(330, 118, 183, 38))#dimensions and position

        #label above model combo box
        self.SelectModelLabel = QtWidgets.QLabel(self.centralwidget)#define label
        self.SelectModelLabel.setGeometry(QtCore.QRect(750, 118, 183, 38))#dimensions and position

        #label above sort by combo box
        self.SelectSortLabel = QtWidgets.QLabel(self.centralwidget)#define label
        self.SelectSortLabel.setGeometry(QtCore.QRect(1170, 118, 183, 38))#dimensions and position

        #page number label next to pageup/pagedown button
        self.PageNumberLabel = QtWidgets.QLabel(self.centralwidget)#define label
        self.PageNumberLabel.setGeometry(QtCore.QRect(390, 307, 333, 38))#dimensions and position

        self.line_1 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_1.setGeometry(QtCore.QRect(90, 396, 1773, 38))#dimensions and position
        self.line_1.setFrameShape(QtWidgets.QFrame.HLine)#horizontal
        self.line_1.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_2 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_2.setGeometry(QtCore.QRect(90, 514, 1773, 38))#dimensions and position
        self.line_2.setFrameShape(QtWidgets.QFrame.HLine)#horizontal
        self.line_2.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_3 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_3.setGeometry(QtCore.QRect(90, 537, 1773, 38))#dimensions and position
        self.line_3.setFrameShape(QtWidgets.QFrame.HLine)#horizontal
        self.line_3.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_4 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_4.setGeometry(QtCore.QRect(90, 655, 1773, 38))#dimensions and position
        self.line_4.setFrameShape(QtWidgets.QFrame.HLine)#horizontal
        self.line_4.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_5 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_5.setGeometry(QtCore.QRect(90, 679, 1773, 38))#dimensions and position
        self.line_5.setFrameShape(QtWidgets.QFrame.HLine)#horizontal
        self.line_5.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_6 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_6.setGeometry(QtCore.QRect(90, 797, 1773, 38))#dimensions and position
        self.line_6.setFrameShape(QtWidgets.QFrame.HLine)#horizontal
        self.line_6.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_7 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_7.setGeometry(QtCore.QRect(90, 820, 1773, 38))#dimensions and position
        self.line_7.setFrameShape(QtWidgets.QFrame.HLine)#horizontal
        self.line_7.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_8 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_8.setGeometry(QtCore.QRect(90, 935, 1773, 38))#dimensions and position
        self.line_8.setFrameShape(QtWidgets.QFrame.HLine)#horizontal
        self.line_8.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_9 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_9.setGeometry(QtCore.QRect(60, 414, 60, 120))#dimensions and position
        self.line_9.setFrameShape(QtWidgets.QFrame.VLine)#vertical
        self.line_9.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_10 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_10.setGeometry(QtCore.QRect(60, 556, 60, 120))#dimensions and position
        self.line_10.setFrameShape(QtWidgets.QFrame.VLine)#vertical
        self.line_10.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_11 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_11.setGeometry(QtCore.QRect(60, 697, 60, 120))#dimensions and position
        self.line_11.setFrameShape(QtWidgets.QFrame.VLine)#vertical
        self.line_11.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_12 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_12.setGeometry(QtCore.QRect(60, 839, 60, 120))#dimensions and position
        self.line_12.setFrameShape(QtWidgets.QFrame.VLine)#vertical
        self.line_12.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_13 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_13.setGeometry(QtCore.QRect(1830, 414, 60, 120))#dimensions and position
        self.line_13.setFrameShape(QtWidgets.QFrame.VLine)#vertical
        self.line_13.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_14 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_14.setGeometry(QtCore.QRect(1830, 556, 60, 120))#dimensions and position
        self.line_14.setFrameShape(QtWidgets.QFrame.VLine)#vertical
        self.line_14.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_15 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_15.setGeometry(QtCore.QRect(1830, 697, 60, 120))#dimensions and position
        self.line_15.setFrameShape(QtWidgets.QFrame.VLine)#vertical
        self.line_15.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_16 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_16.setGeometry(QtCore.QRect(1830, 839, 60, 120))#dimensions and position
        self.line_16.setFrameShape(QtWidgets.QFrame.VLine)#vertical
        self.line_16.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting

        self.ResultsUIElements = [self.line_1,self.line_2,self.line_3,self.line_4,self.line_5,self.line_6,
                                  self.line_7,self.line_8,self.line_9,self.line_10,self.line_11,self.line_12,
                                  self.line_13,self.line_14,self.line_15,self.line_16,self.item1Button,
                                  self.item1WatchlistButton,self.item2Button,self.item2WatchlistButton,
                                  self.item3Button,self.item3WatchlistButton,self.item4Button,
                                  self.item4WatchlistButton,self.PreviousPageButton,self.NextPageButton]
        if len(self.WEBSCRAPER.valid_products) == 0:
            for element in self.ResultsUIElements:
                element.hide()
        else:
            self.display_products(self.WEBSCRAPER.valid_products,1)

        self.ViewWatchlistButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.ViewWatchlistButton.setGeometry(QtCore.QRect(1000, 5, 175, 67))#dimensions and position
        self.ViewWatchlistButton.clicked.connect(self.ViewWatchlistButtonClicked)

        self.LogOutButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.LogOutButton.setGeometry(QtCore.QRect(1700, 5, 175, 67))#dimensions and position
        self.LogOutButton.clicked.connect(self.LogOutButtonClicked)

        self.GoToChangePasswordButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.GoToChangePasswordButton.setGeometry(QtCore.QRect(1400, 5, 210, 67))#dimensions and position
        self.GoToChangePasswordButton.clicked.connect(self.GoToChangePasswordButtonClicked)
                                                    #method which changes to change password screen

        self.set_all_text()

    def set_all_text(self):
        super().set_all_text()
        self.ManufacturerComboBox.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.ModelComboBox.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.SortByComboBox.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.GPUSearchlabel.setFont(QtGui.QFont("Helvetica",20))#sets font of text
        self.item1NameLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item1Button.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item1WatchlistButton.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item1URLLabel.setFont(QtGui.QFont("Helvetica",9))#sets font of text
        self.item1PriceLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item2URLLabel.setFont(QtGui.QFont("Helvetica",9))#sets font of text
        self.item2NameLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item2PriceLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item2Button.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item2WatchlistButton.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item3URLLabel.setFont(QtGui.QFont("Helvetica",9))#sets font of text
        self.item3NameLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item3PriceLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item3Button.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item3WatchlistButton.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item4URLLabel.setFont(QtGui.QFont("Helvetica",9))#sets font of text
        self.item4NameLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item4PriceLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item4Button.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item4WatchlistButton.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.PreviousPageButton.setFont(QtGui.QFont("Helvetica",16))#sets font of text
        self.NextPageButton.setFont(QtGui.QFont("Helvetica",16))#sets font of text
        self.SearchButton.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.SelectManufacturerLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.SelectModelLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.SelectSortLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.PageNumberLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.GoToChangePasswordButton.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.GoToChangePasswordButton.setText(self.translate("MainWindow", "Change Password"))
        self.GPUSearchlabel.setText(self.translate("MainWindow", "GPU Search"))
        self.item1Button.setText(self.translate("MainWindow", "Go to Website"))
        self.item2Button.setText(self.translate("MainWindow", "Go to Website"))
        self.item3Button.setText(self.translate("MainWindow", "Go to Website"))
        self.item4Button.setText(self.translate("MainWindow", "Go to Website"))
        self.PreviousPageButton.setText(self.translate("MainWindow", "<"))
        self.NextPageButton.setText(self.translate("MainWindow", ">"))
        self.SearchButton.setText(self.translate("MainWindow", "Search"))
        self.SelectManufacturerLabel.setText(self.translate("MainWindow", "Manufacturer"))
        self.SelectModelLabel.setText(self.translate("MainWindow", "Model"))
        self.SelectSortLabel.setText(self.translate("MainWindow", "Sort By"))
        self.ViewWatchlistButton.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.ViewWatchlistButton.setText(self.translate("MainWindow", "View Watchlist"))
        self.LogOutButton.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.LogOutButton.setText(self.translate("MainWindow", "Log Out"))
        self.GoToChangePasswordButton.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.GoToChangePasswordButton.setText(self.translate("MainWindow", "Change Password"))

    def ManufacturerOptionChanged(self,option_index): 
        self.ModelComboBox.clear() #clears model combo box options
        models = [self.AnyModels,self.NvidiaModels,self.AMDModels,self.IntelModels] #list of all model lists
        self.ModelComboBox.addItems(models[option_index]) #adds the model options based on selected manfacturer

    def SearchButtonClicked(self): #called when search button is clicked
        manufacturer = self.ManufacturerComboBox.currentText()#get combobox selected option
        model = self.ModelComboBox.currentText()#get combobox selected option
        sort = self.SortByComboBox.currentText()#get combobox selected option
        for element in self.ResultsUIElements:
            element.hide()
        if manufacturer == "Any":
            search_criteria = ""      #no specfic search criteria
        elif manufacturer == "Nvidia": 
            search_strings = ["GeForce","4090","4080","4070","4060","3090","3080","3070",
                              "3060","3050","2080","2070","2060","GTX","Quadro","GT"]
            model_index = self.NvidiaModels.index(model)
            #allocates search criteria string based on model option selected
            search_criteria = search_strings[model_index]
        elif manufacturer == "AMD":
            search_strings = ["RX","7900","7800","7700","7600","6950","6900","6800","6700",
                              "6750","6600","6500","6400","RX 5"]
            model_index = self.AMDModels.index(model)
            #allocates search criteria string based on model option selected
            search_criteria = search_strings[model_index]
        else:
            search_strings = ["ARC","A770","A750","A580","A380","A310"]
            model_index = self.IntelModels.index(model)
            #allocates search criteria string based on model option selected
            search_criteria = search_strings[model_index]

        sort_order = self.sort_options.index(sort) #sort order is equal to combo box index
        #0 - no specific sort criteria
        #1 - sort ascending order of price
        #2 - sort descending order of price
        try:
            self.WEBSCRAPER.search_websites(sort_order,search_criteria) #search websites
            self.display_products(self.WEBSCRAPER.valid_products,1) #display products from page 1
        except common.exceptions.WebDriverException: #if lost connection to chromedriver
            #create error messagebox
            internet_error_box = QtWidgets.QMessageBox.critical(self.centralwidget,"Error","No Internet Connection",
                                                                QtWidgets.QMessageBox.Retry,QtWidgets.QMessageBox.Ok)
            if internet_error_box == QtWidgets.QMessageBox.Retry: #if retry button clicked
                self.WEBSCRAPER.__init__()   #initialises webscraper again
                self.SearchButtonClicked() #search again



    def display_products(self,products,page_num): #display products for the given page number
        number_of_products = len(products)
        if number_of_products == 0: #if no products found
            #message box which shows no products found
            no_products_msg = QtWidgets.QMessageBox.information(self.centralwidget,
                                        "Search Results",
                                        "No Products Found That Match Search Criteria",
                                        QtWidgets.QMessageBox.Ok)
            return
        else:
            
            if number_of_products % 4 == 0: #if divisible by 4
                max_pages = (number_of_products // 4)
            else:
                max_pages = (number_of_products // 4) + 1
            if page_num <= max_pages and page_num >= 1: #checks it is valid page number
                self.page_number = page_num #set page number to new page number
                lower_index = 4 * (page_num-1) #list index of first product to be displyed
                if page_num == max_pages: #if last page
                    items_on_page = number_of_products % 4
                    #list of products to display
                    products_to_display = products[lower_index:lower_index+items_on_page]
                    #adds empty products so nothing displays in remaining rows
                    products_to_display += (4 - items_on_page) * [Product("","","")]
                else:
                    products_to_display = products[lower_index:lower_index+4]
                
                #display product 1 details
                self.item1NameLabel.setText(products_to_display[0].name)
                self.item1URLLabel.setText(products_to_display[0].url)
                if products_to_display[0].price == "": #if price is empty
                    self.item1PriceLabel.setText("")
                    self.item1Button.hide()
                    self.item1WatchlistButton.hide()
                else: #if price is not empty
                    self.item1PriceLabel.setText("£"+str(products_to_display[0].price))
                    self.item1Button.show()
                    self.item1WatchlistButton.show()
                    try: self.item1Button.clicked.disconnect() #remove action from button
                    #open browser window to URL
                    except TypeError: 
                        self.item1Button.clicked.connect(lambda: webbrowser.open(products_to_display[0].url,2))
        
                    #if product is not in watchlist
                    if not self.USER.item_in_watchlist(products_to_display[0]):
                        self.item1WatchlistButton.setText("Add to Watchlist") #set text
                        try: self.item1WatchlistButton.clicked.disconnect()#remove action
                        except TypeError: pass
                        finally: self.item1WatchlistButton.clicked.connect(  #always adds action
                                lambda: self.AddToWatchlistButtonClicked(self.item1WatchlistButton,products_to_display[0]))
                    else: #if product is in watchlist
                        self.item1WatchlistButton.setText("Remove From Watchlist")#set text
                        try: self.item1WatchlistButton.clicked.disconnect()#remove action
                        except TypeError:pass
                        finally: self.item1WatchlistButton.clicked.connect(  #always adds action
                                lambda: self.RemoveFromWatchlistButtonClicked(self.item1WatchlistButton,products_to_display[0]))

                #display product 2 details
                self.item2NameLabel.setText(products_to_display[1].name)
                self.item2URLLabel.setText(products_to_display[1].url)
                if products_to_display[1].price == "": #if price is empty
                    self.item2PriceLabel.setText("")
                    self.item2Button.hide()
                    self.item2WatchlistButton.hide()
                else: #if price is not empty
                    self.item2PriceLabel.setText("£"+str(products_to_display[1].price))
                    self.item2Button.show()
                    self.item2WatchlistButton.show()
                    try: self.item2Button.clicked.disconnect() #remove action from button
                    #open browser window to URL
                    except TypeError: 
                        self.item2Button.clicked.connect(lambda: webbrowser.open(products_to_display[1].url,2))

                    #if product is not in watchlist
                    if not self.USER.item_in_watchlist(products_to_display[1]):
                        self.item2WatchlistButton.setText("Add to Watchlist") #set text
                        try: self.item2WatchlistButton.clicked.disconnect()#remove action
                        except TypeError: pass
                        finally: self.item2WatchlistButton.clicked.connect(
                                lambda: self.AddToWatchlistButtonClicked(self.item2WatchlistButton,products_to_display[1]))
                    else: #if product is in watchlist
                        self.item2WatchlistButton.setText("Remove From Watchlist")#set text
                        try: self.item2WatchlistButton.clicked.disconnect()#remove action
                        except TypeError: pass
                        finally: self.item2WatchlistButton.clicked.connect(
                                lambda: self.RemoveFromWatchlistButtonClicked(self.item2WatchlistButton,products_to_display[1]))

                #display product 3 details
                self.item3NameLabel.setText(products_to_display[2].name)
                self.item3URLLabel.setText(products_to_display[2].url)
                if products_to_display[2].price == "": #if price is empty
                    self.item3PriceLabel.setText("")
                    self.item3Button.hide()
                    self.item3WatchlistButton.hide()
                else: #if price is not empty
                    self.item3PriceLabel.setText("£"+str(products_to_display[2].price))
                    self.item3Button.show()
                    self.item3WatchlistButton.show()
                    try: self.item3Button.clicked.disconnect() #remove action from button
                    #open browser window to URL
                    except TypeError: 
                        self.item3Button.clicked.connect(lambda: webbrowser.open(products_to_display[2].url,2))

                    #if product is not in watchlist
                    if not self.USER.item_in_watchlist(products_to_display[2]):
                        self.item3WatchlistButton.setText("Add to Watchlist") #set text
                        try: self.item3WatchlistButton.clicked.disconnect()#remove action
                        except TypeError: pass
                        finally: self.item3WatchlistButton.clicked.connect(
                                lambda: self.AddToWatchlistButtonClicked(self.item3WatchlistButton,products_to_display[2]))
                    else: #if product is in watchlist
                        self.item3WatchlistButton.setText("Remove From Watchlist")#set text
                        try: self.item3WatchlistButton.clicked.disconnect()#remove action
                        except TypeError: pass
                        finally: self.item3WatchlistButton.clicked.connect(
                                lambda: self.RemoveFromWatchlistButtonClicked(self.item3WatchlistButton,products_to_display[2]))

                #display product 4 details
                self.item4NameLabel.setText(products_to_display[3].name)
                self.item4URLLabel.setText(products_to_display[3].url)
                if products_to_display[3].price == "": #if price is empty
                    self.item4PriceLabel.setText("")
                    self.item4Button.hide()
                    self.item4WatchlistButton.hide()
                else: #if price is not empty
                    self.item4PriceLabel.setText("£"+str(products_to_display[3].price))
                    self.item4Button.show()
                    self.item4WatchlistButton.show()

                    try: self.item4Button.clicked.disconnect() #remove action from button
                    #open browser window to URL
                    except TypeError: 
                        self.item4Button.clicked.connect(lambda: webbrowser.open(products_to_display[3].url,2))

                    #if product is not in watchlist
                    if not self.USER.item_in_watchlist(products_to_display[3]):
                        self.item4WatchlistButton.setText("Add to Watchlist") #set text
                        try: self.item4WatchlistButton.clicked.disconnect()#remove action
                        except TypeError: pass
                        finally: self.item4WatchlistButton.clicked.connect(
                                lambda: self.AddToWatchlistButtonClicked(self.item4WatchlistButton,products_to_display[3]))
                    else: #if product is in watchlist
                        self.item4WatchlistButton.setText("Remove From Watchlist")#set text
                        try: self.item4WatchlistButton.clicked.disconnect()#remove action
                        except TypeError:#if button has no action, add correct action
                            self.item4WatchlistButton.clicked.connect(
                                lambda: self.RemoveFromWatchlistButtonClicked(self.item4WatchlistButton,products_to_display[3]))

                #display page number
                self.PageNumberLabel.setText("Page "+str(self.page_number)+" of "+str(max_pages))
                for element in self.ResultsUIElements:
                    element.show() #shows results UI elements

    #when "Add to Watchlist" button is clicked
    def AddToWatchlistButtonClicked(self,button,product):
        self.USER.add_to_watchlist(product) #add product to user's watchlist
        self.DATABASE.save_watchlist(self.USER)  #overwrite watchlist in database
        button.clicked.disconnect()  #remove action from button
        #set new action to remove from watchlist
        button.clicked.connect(lambda:self.RemoveFromWatchlistButtonClicked(button,product))
        button.setText("Remove From Watchlist") #set new text

    #when remove from watchlist button is clicked
    def RemoveFromWatchlistButtonClicked(self,button,product):
        self.USER.remove_from_watchlist(product) #remove product from user's watchlist
        self.DATABASE.save_watchlist(self.USER) #overwrite watchlist in database
        button.clicked.disconnect() #remove action from button
        #set new action to add to watchlist
        button.clicked.connect(lambda:self.AddToWatchlistButtonClicked(button,product))
        button.setText("Add To Watchlist") #set new text

    def ViewWatchlistButtonClicked(self):
        self.ParentWindow.Current_UI = WatchlistUI(self.ParentWindow,self.WEBSCRAPER,self.DATABASE,self.USER)

    def LogOutButtonClicked(self): #when button is clicked, the user is logged out and login UI displays
        self.ParentWindow.Current_UI = LoginUI(self.ParentWindow,self.WEBSCRAPER,self.DATABASE)

    def GoToChangePasswordButtonClicked(self): #displays change password UI when button is clicked
        self.ParentWindow.Current_UI = ChangePasswordUI(self.ParentWindow,self.WEBSCRAPER,self.DATABASE,self.USER)

#login screen
class LoginUI(UserInterface):
    def __init__(self,ParentWindow,WEBSCRAPER,DATABASE) -> None:
        #calls parent constructor
        super().__init__(ParentWindow,WEBSCRAPER,DATABASE)
        
    def setupUI(self):
        super().setupUI() #calls parent class setupUI method
        self.LoginButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.LoginButton.setGeometry(QtCore.QRect(300, 650, 600, 100))#dimensions and position

        self.CreateAccountButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.CreateAccountButton.setGeometry(QtCore.QRect(1020, 650, 600, 100))#dimensions and position

        self.EmailTextBox = QtWidgets.QLineEdit(self.centralwidget)#defines textbox
        self.EmailTextBox.setGeometry(QtCore.QRect(610, 300, 700, 100))#dimensions and position

        self.PasswordTextBox = QtWidgets.QLineEdit(self.centralwidget)#defines textbox
        self.PasswordTextBox.setGeometry(QtCore.QRect(610, 450, 700, 100))#dimensions and position

        self.EnterEmailLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.EnterEmailLabel.setGeometry(QtCore.QRect(220, 320, 1083, 38))#dimensions and position

        self.EnterPasswordLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.EnterPasswordLabel.setGeometry(QtCore.QRect(220, 470, 1083, 38))#dimensions and position

        self.OrLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.OrLabel.setGeometry(QtCore.QRect(930, 660, 100, 75))#dimensions and position

        self.TitleLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.TitleLabel.setGeometry(QtCore.QRect(720, 80, 1000, 150))#dimensions and position
        self.set_all_text()

        #button calls LoginButtonClicked method
        self.LoginButton.clicked.connect(self.LoginButtonClicked)
        
        #button calls CreateAccountButtonClicked method
        self.CreateAccountButton.clicked.connect(self.CreateAccountButtonClicked)

    def set_all_text(self):
        super().set_all_text() #calls parent class set_all_text method

        self.LoginButton.setFont(QtGui.QFont("Helvetica",20))#sets font of text
        self.LoginButton.setText(self.translate("MainWindow", "Login"))

        self.CreateAccountButton.setFont(QtGui.QFont("Helvetica",20))#sets font of text
        self.CreateAccountButton.setText(self.translate("MainWindow", "Create Account and Login"))

        self.EmailTextBox.setFont(QtGui.QFont("Helvetica",20))#sets font of text
        self.PasswordTextBox.setFont(QtGui.QFont("Helvetica",20))#sets font of text
        self.EnterEmailLabel.setFont(QtGui.QFont("Helvetica",20))#sets font of text
        self.EnterEmailLabel.setText(self.translate("MainWindow", "Enter Email Address"))
        self.EnterPasswordLabel.setFont(QtGui.QFont("Helvetica",20))#sets font of text
        self.EnterPasswordLabel.setText(self.translate("MainWindow", "Enter Password"))
        self.OrLabel.setFont(QtGui.QFont("Helvetica",20))#sets font of text
        self.OrLabel.setText(self.translate("MainWindow", "OR"))
        self.TitleLabel.setFont(QtGui.QFont("Helvetica",40))#sets font of text
        self.TitleLabel.setText(self.translate("MainWindow", "Login Screen"))

    def validate_details(self,USER,entered_email,entered_password):#checks details are valid
        #check email is valid email
        email_validity = USER.check_valid_email(entered_email) #returns validity message
        if email_validity != "Valid": #if email is invalid
            #show error message box with approprite message
            invalid_email_error_box = QtWidgets.QMessageBox.critical(self.centralwidget,
                                "Invalid Details",email_validity,QtWidgets.QMessageBox.Ok)
            return False
        #check password is valid password
        password_validity = USER.check_valid_password(entered_password)
        if password_validity != "Valid": #if password is invalid
            #show error message box with approprite message
            invalid_password_error_box = QtWidgets.QMessageBox.critical(self.centralwidget,
                                "Invalid Details",password_validity,QtWidgets.QMessageBox.Ok)
            return False
        USER.set_email(entered_email) #set current user's email
        return True #details are valid

    def LoginButtonClicked(self):
        entered_email = self.EmailTextBox.text() #get email text box contents
        entered_password = self.PasswordTextBox.text() #get password text box contents
        USER = User() #instantiate user object
        if self.validate_details(USER,entered_email,entered_password): #returns true if details are valid
        
            #checks if entered details match details in database
            details_correct = self.DATABASE.compare_details(entered_email,entered_password)
            if details_correct != "Valid": #if details are not correct
                incorect_details_error_box = QtWidgets.QMessageBox.critical(self.centralwidget,
                                    "Incorrect Details",details_correct,QtWidgets.QMessageBox.Ok)
                return
            else:
                #if user has successfully logged in
                login_msg_box = QtWidgets.QMessageBox.information(self.centralwidget,"Login Successful",
                                "You Have Been Successfully Loggged In",QtWidgets.QMessageBox.Ok)
                USER.set_password(self.DATABASE,entered_password) #sets the current user's password
                self.DATABASE.get_stored_watchlist(USER)  #gets the stored watchlist of the user
                #changes to GPU search screen
                self.ParentWindow.Current_UI = GPUSearchUI(self.ParentWindow,self.WEBSCRAPER,self.DATABASE,USER)


    def CreateAccountButtonClicked(self): #if create account button is clicked
        entered_email = self.EmailTextBox.text() #get text from email text box
        entered_password = self.PasswordTextBox.text() # get text from password text box
        USER = User() # instantiate user object
        if self.validate_details(USER,entered_email,entered_password): #returns true if details are valid
            USER.set_email(entered_email) #set current user email
            USER.set_password(self.DATABASE,entered_password) # set current user password
            #create new account in database
            create_user_text = self.DATABASE.create_user(USER)  #create user in database

            if create_user_text == "Account Created Successfully.": #if account created successfully
                #show message box
                create_user_msg_box = QtWidgets.QMessageBox.information(self.centralwidget,"Account Creation",
                        "Account Created Successfully.",QtWidgets.QMessageBox.Ok)
                self.ParentWindow.Current_UI = GPUSearchUI(self.ParentWindow,self.WEBSCRAPER,self.DATABASE,USER)
            else: # if account already exists
                #show error message box
                create_user_msg_box = QtWidgets.QMessageBox.critical(self.centralwidget,"Account Creation",
                            "Account Already Exists. Please Login.",QtWidgets.QMessageBox.Ok)
                return
        else:
            return
        
#login screen
class ChangePasswordUI(UserInterface):
    def __init__(self,ParentWindow,WEBSCRAPER,DATABASE,USER) -> None:
        #calls parent constructor
        self.USER = USER
        super().__init__(ParentWindow,WEBSCRAPER,DATABASE)
        
    def setupUI(self):
        super().setupUI() #calls parent class setupUI method
        self.ChangePasswordButton = QtWidgets.QPushButton(self.centralwidget)#defines change password button
        self.ChangePasswordButton.setGeometry(QtCore.QRect(560, 650, 800, 100))#dimensions and position
        self.CurrentPasswordTextBox = QtWidgets.QLineEdit(self.centralwidget)#defines textbox
        self.CurrentPasswordTextBox.setGeometry(QtCore.QRect(610, 300, 700, 100))#dimensions and position
        self.NewPasswordTextBox = QtWidgets.QLineEdit(self.centralwidget)#defines textbox
        self.NewPasswordTextBox.setGeometry(QtCore.QRect(610, 450, 700, 100))#dimensions and position
        self.EnterCurrentPasswordLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.EnterCurrentPasswordLabel.setGeometry(QtCore.QRect(130, 320, 1083, 38))#dimensions and position
        self.EnterNewPasswordLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.EnterNewPasswordLabel.setGeometry(QtCore.QRect(140, 470, 1083, 38))#dimensions and position
        self.TitleLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.TitleLabel.setGeometry(QtCore.QRect(600, 80, 1000, 150))#dimensions and position
        self.GoToSearchButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.GoToSearchButton.setGeometry(QtCore.QRect(1400, 5, 210, 67))#dimensions and position
        self.GoToSearchButton.clicked.connect(self.GoToSearchButtonClicked) #goes to GPU search when clicked
        self.set_all_text()
        #button calls ChangePasswordButtonClicked method
        self.ChangePasswordButton.clicked.connect(self.ChangePasswordButtonClicked)


    def set_all_text(self):
        super().set_all_text() #calls parent class set_all_text method

        self.ChangePasswordButton.setFont(QtGui.QFont("Helvetica",20))#sets font of text
        self.ChangePasswordButton.setText(self.translate("MainWindow", "Change Password"))

        self.CurrentPasswordTextBox.setFont(QtGui.QFont("Helvetica",20))#sets font of text
        self.NewPasswordTextBox.setFont(QtGui.QFont("Helvetica",20))#sets font of text
        self.EnterCurrentPasswordLabel.setFont(QtGui.QFont("Helvetica",20))#sets font of text
        self.EnterCurrentPasswordLabel.setText(self.translate("MainWindow", "Enter Current Password"))
        self.EnterNewPasswordLabel.setFont(QtGui.QFont("Helvetica",20))#sets font of text
        self.EnterNewPasswordLabel.setText(self.translate("MainWindow", "Enter New Password"))
        self.TitleLabel.setFont(QtGui.QFont("Helvetica",40))#sets font of text
        self.TitleLabel.setText(self.translate("MainWindow", "Change Password Screen"))
        self.GoToSearchButton.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.GoToSearchButton.setText(self.translate("MainWindow", "Back to GPU Search"))

    def validate_details(self,USER,entered_new_password):#checks details are valid
        #check password is valid password
        password_validity = USER.check_valid_password(entered_new_password)
        if password_validity != "Valid": #if password is invalid
            #show error message box with approprite message
            invalid_password_error_box = QtWidgets.QMessageBox.critical(self.centralwidget,
                                "Invalid Password",password_validity,QtWidgets.QMessageBox.Ok)
            return False
        return True #details are valid

    def ChangePasswordButtonClicked(self):
        entered_current_password = self.CurrentPasswordTextBox.text() #get email text box contents
        entered_new_password = self.NewPasswordTextBox.text() #get password text box contents
        
        #checks if entered details match details in database
        details_correct = self.DATABASE.compare_details(self.USER.get_email(),entered_current_password)
        if details_correct != "Valid": #if details are not correct
            incorect_details_error_box = QtWidgets.QMessageBox.critical(self.centralwidget,
                                "Incorrect Details",details_correct,QtWidgets.QMessageBox.Ok)
            return
        else:
            if self.validate_details(self.USER,entered_new_password): #returns true if details are valid
                #if user has successfully logged in
                login_msg_box = QtWidgets.QMessageBox.information(self.centralwidget,"Password Change Successful",
                                "Your Password Has Been Successfully Changed",QtWidgets.QMessageBox.Ok)

                self.USER.set_password(self.DATABASE,entered_new_password) #sets the current user's password
                self.DATABASE.update_password(self.USER)
                #changes to GPU search screen
                self.ParentWindow.Current_UI = GPUSearchUI(self.ParentWindow,self.WEBSCRAPER,self.DATABASE,self.USER)
            else:
                return

    def GoToSearchButtonClicked(self): #displays GPU search UI when button is clicked
        self.ParentWindow.Current_UI = GPUSearchUI(self.ParentWindow,self.WEBSCRAPER,self.DATABASE,self.USER)

    
            
class WatchlistUI(UserInterface): #GPU search User Interface
    def __init__(self,ParentWindow,WEBSCRAPER,DATABASE,USER) -> None:
        self.USER = USER
        super().__init__(ParentWindow,WEBSCRAPER,DATABASE)

    def setupUI(self): #defines elements that make up user interface
        super().setupUI() #runs parent class setup method

        #defines title label
        self.WatchlistTitleLabel = QtWidgets.QLabel(self.centralwidget)  #defines label
        self.WatchlistTitleLabel.setGeometry(QtCore.QRect(300, 24, 303, 97)) #dimensions and position

        #first item in results list
        self.item1NameLabel = QtWidgets.QLabel(self.centralwidget) #defines label
        self.item1NameLabel.setGeometry(QtCore.QRect(120, 281, 1083, 38))#dimensions and position
        self.item1Button = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.item1Button.setGeometry(QtCore.QRect(1590, 281, 243, 50))#dimensions and position
        self.item1WatchlistButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.item1WatchlistButton.setGeometry(QtCore.QRect(1590, 327, 243, 50))#dimensions and position
        self.item1URLLabel = QtWidgets.QLabel(self.centralwidget) #defines label
        self.item1URLLabel.setGeometry(QtCore.QRect(120, 329, 1083, 38))#dimensions and position
        self.item1PriceLabel = QtWidgets.QLabel(self.centralwidget) #defines label
        self.item1PriceLabel.setGeometry(QtCore.QRect(1260, 305, 243, 38))#dimensions and position

        #first item in results list
        self.item2NameLabel = QtWidgets.QLabel(self.centralwidget) #defines label
        self.item2NameLabel.setGeometry(QtCore.QRect(120, 424, 1083, 38))#dimensions and position
        self.item2Button = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.item2Button.setGeometry(QtCore.QRect(1590, 424, 243, 50))#dimensions and position
        self.item2WatchlistButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.item2WatchlistButton.setGeometry(QtCore.QRect(1590, 470, 243, 50))#dimensions and position
        self.item2URLLabel = QtWidgets.QLabel(self.centralwidget) #defines label
        self.item2URLLabel.setGeometry(QtCore.QRect(120, 472, 1083, 38))#dimensions and position
        self.item2PriceLabel = QtWidgets.QLabel(self.centralwidget) #defines label
        self.item2PriceLabel.setGeometry(QtCore.QRect(1260, 448, 243, 38))#dimensions and position

        #second item in results list
        self.item3URLLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.item3URLLabel.setGeometry(QtCore.QRect(120, 613, 1083, 38))#dimensions and position
        self.item3NameLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.item3NameLabel.setGeometry(QtCore.QRect(120, 567, 1083, 38))#dimensions and position
        self.item3PriceLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.item3PriceLabel.setGeometry(QtCore.QRect(1260, 590, 243, 38))#dimensions and position
        self.item3Button = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.item3Button.setGeometry(QtCore.QRect(1590, 567, 243, 50))#dimensions and position
        self.item3WatchlistButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.item3WatchlistButton.setGeometry(QtCore.QRect(1590, 613, 243, 50))#dimensions and position

        #third item in results list
        self.item4URLLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.item4URLLabel.setGeometry(QtCore.QRect(120, 755, 1083, 38))#dimensions and position
        self.item4NameLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.item4NameLabel.setGeometry(QtCore.QRect(120, 707, 1083, 38))#dimensions and position
        self.item4PriceLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.item4PriceLabel.setGeometry(QtCore.QRect(1260, 731, 243, 38))#dimensions and position
        self.item4Button = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.item4Button.setGeometry(QtCore.QRect(1590, 707, 243, 50))#dimensions and position
        self.item4WatchlistButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.item4WatchlistButton.setGeometry(QtCore.QRect(1590, 753, 243, 50))#dimensions and position

        #fourth item in results list
        self.item5URLLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.item5URLLabel.setGeometry(QtCore.QRect(120, 896, 1083, 38))#dimensions and position
        self.item5NameLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.item5NameLabel.setGeometry(QtCore.QRect(120, 849, 1083, 38))#dimensions and position
        self.item5PriceLabel = QtWidgets.QLabel(self.centralwidget)#defines label
        self.item5PriceLabel.setGeometry(QtCore.QRect(1260, 872, 243, 38))#dimensions and position
        self.item5Button = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.item5Button.setGeometry(QtCore.QRect(1590, 849, 243, 50))#dimensions and position
        self.item5WatchlistButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.item5WatchlistButton.setGeometry(QtCore.QRect(1590, 895, 243, 50))#dimensions and position

        self.page_number = 1   #sets results page number to 1 initially

        self.PreviousPageButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.PreviousPageButton.setGeometry(QtCore.QRect(120, 162, 123, 97))#dimensions and position
        self.PreviousPageButton.clicked.connect(lambda: self.display_products(self.USER.get_watchlist(),self.page_number-1))

        self.NextPageButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.NextPageButton.setGeometry(QtCore.QRect(240, 162, 123, 97))#dimensions and position
        self.NextPageButton.clicked.connect(lambda: self.display_products(self.USER.get_watchlist(),self.page_number+1))

        #refresh button
        self.RefreshButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.RefreshButton.setGeometry(QtCore.QRect(1450, 141, 403, 97))#dimensions and position
        self.RefreshButton.clicked.connect(self.RefreshButtonClicked)

        self.sort_options = ["No Specific Sort Criterion","Lowest to Highest Price","Highest to Lowest Price"]
                            #options in sort by combo box
        self.SortByComboBox = QtWidgets.QComboBox(self.centralwidget)#defines combobox
        self.SortByComboBox.setGeometry(QtCore.QRect(710, 165, 303, 52))#dimensions and position
        self.SortByComboBox.addItems(self.sort_options) #add sort options to combo box options
        self.SortByComboBox.currentIndexChanged[int].connect(self.SortOptionChanged) 
        #method is caled when combo box option is changed

        #label above sort by combo box
        self.SelectSortLabel = QtWidgets.QLabel(self.centralwidget)#define label
        self.SelectSortLabel.setGeometry(QtCore.QRect(770, 118, 183, 38))#dimensions and position

        self.line_1 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_1.setGeometry(QtCore.QRect(90, 396, 1773, 38))#dimensions and position
        self.line_1.setFrameShape(QtWidgets.QFrame.HLine)#horizontal
        self.line_1.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_2 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_2.setGeometry(QtCore.QRect(90, 514, 1773, 38))#dimensions and position
        self.line_2.setFrameShape(QtWidgets.QFrame.HLine)#horizontal
        self.line_2.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_3 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_3.setGeometry(QtCore.QRect(90, 537, 1773, 38))#dimensions and position
        self.line_3.setFrameShape(QtWidgets.QFrame.HLine)#horizontal
        self.line_3.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_4 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_4.setGeometry(QtCore.QRect(90, 655, 1773, 38))#dimensions and position
        self.line_4.setFrameShape(QtWidgets.QFrame.HLine)#horizontal
        self.line_4.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_5 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_5.setGeometry(QtCore.QRect(90, 679, 1773, 38))#dimensions and position
        self.line_5.setFrameShape(QtWidgets.QFrame.HLine)#horizontal
        self.line_5.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_6 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_6.setGeometry(QtCore.QRect(90, 797, 1773, 38))#dimensions and position
        self.line_6.setFrameShape(QtWidgets.QFrame.HLine)#horizontal
        self.line_6.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_7 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_7.setGeometry(QtCore.QRect(90, 820, 1773, 38))#dimensions and position
        self.line_7.setFrameShape(QtWidgets.QFrame.HLine)#horizontal
        self.line_7.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_8 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_8.setGeometry(QtCore.QRect(90, 935, 1773, 38))#dimensions and position
        self.line_8.setFrameShape(QtWidgets.QFrame.HLine)#horizontal
        self.line_8.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_9 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_9.setGeometry(QtCore.QRect(60, 414, 60, 120))#dimensions and position
        self.line_9.setFrameShape(QtWidgets.QFrame.VLine)#vertical
        self.line_9.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_10 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_10.setGeometry(QtCore.QRect(60, 556, 60, 120))#dimensions and position
        self.line_10.setFrameShape(QtWidgets.QFrame.VLine)#vertical
        self.line_10.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_11 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_11.setGeometry(QtCore.QRect(60, 697, 60, 120))#dimensions and position
        self.line_11.setFrameShape(QtWidgets.QFrame.VLine)#vertical
        self.line_11.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_12 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_12.setGeometry(QtCore.QRect(60, 839, 60, 120))#dimensions and position
        self.line_12.setFrameShape(QtWidgets.QFrame.VLine)#vertical
        self.line_12.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_13 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_13.setGeometry(QtCore.QRect(1830, 414, 60, 120))#dimensions and position
        self.line_13.setFrameShape(QtWidgets.QFrame.VLine)#vertical
        self.line_13.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_14 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_14.setGeometry(QtCore.QRect(1830, 556, 60, 120))#dimensions and position
        self.line_14.setFrameShape(QtWidgets.QFrame.VLine)#vertical
        self.line_14.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_15 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_15.setGeometry(QtCore.QRect(1830, 697, 60, 120))#dimensions and position
        self.line_15.setFrameShape(QtWidgets.QFrame.VLine)#vertical
        self.line_15.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_16 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_16.setGeometry(QtCore.QRect(1830, 839, 60, 120))#dimensions and position
        self.line_16.setFrameShape(QtWidgets.QFrame.VLine)#vertical
        self.line_16.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_17 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_17.setGeometry(QtCore.QRect(90, 255, 1773, 38))#dimensions and position
        self.line_17.setFrameShape(QtWidgets.QFrame.HLine)#horizontal
        self.line_17.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_18 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_18.setGeometry(QtCore.QRect(90, 373, 1773, 38))#dimensions and position
        self.line_18.setFrameShape(QtWidgets.QFrame.HLine)#horizontal
        self.line_18.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_19 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_19.setGeometry(QtCore.QRect(60, 275, 60, 120))#dimensions and position
        self.line_19.setFrameShape(QtWidgets.QFrame.VLine)#vertical
        self.line_19.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting
        self.line_20 = QtWidgets.QFrame(self.centralwidget)#defines line
        self.line_20.setGeometry(QtCore.QRect(1830, 275, 60, 120))#dimensions and position
        self.line_20.setFrameShape(QtWidgets.QFrame.VLine)#vertical
        self.line_20.setFrameShadow(QtWidgets.QFrame.Sunken)#Sunken line shadow formatting

        #page number label next to pageup/pagedown button
        self.PageNumberLabel = QtWidgets.QLabel(self.centralwidget)#define label
        self.PageNumberLabel.setGeometry(QtCore.QRect(390, 164, 333, 38))#dimensions and position

        self.NoProductsLabel = QtWidgets.QLabel(self.centralwidget)#define label
        self.NoProductsLabel.setGeometry(QtCore.QRect(590, 364, 1000, 200))#dimensions and position

        self.WatchlistUIElements = [self.item1Button,self.item1NameLabel,self.item1URLLabel,self.item1WatchlistButton,self.item1PriceLabel,
                                    self.item2Button,self.item2NameLabel,self.item2URLLabel,self.item2WatchlistButton,self.item2PriceLabel,
                                    self.item3Button,self.item3NameLabel,self.item3URLLabel,self.item3WatchlistButton,self.item3PriceLabel,
                                    self.item4Button,self.item4NameLabel,self.item4URLLabel,self.item4WatchlistButton,self.item4PriceLabel,
                                    self.item5Button,self.item5NameLabel,self.item5URLLabel,self.item5WatchlistButton,self.item5PriceLabel,
                                    self.NextPageButton,self.PreviousPageButton,self.line_1,self.line_2,self.line_3,self.line_4,self.line_5,
                                    self.line_6,self.line_7,self.line_8,self.line_9,self.line_10,self.line_11,self.line_12,self.line_13,
                                    self.line_14,self.line_15,self.line_16,self.line_17,self.line_18,self.line_19,self.line_20,self.RefreshButton,
                                    self.PageNumberLabel]
        
        self.GoToSearchButton = QtWidgets.QPushButton(self.centralwidget)#defines button
        self.GoToSearchButton.setGeometry(QtCore.QRect(1000, 5, 225, 67))#dimensions and position
        self.GoToSearchButton.clicked.connect(self.GoToSearchButtonClicked)

        self.set_all_text()
        self.display_products(self.USER.get_watchlist(),1)

    def set_all_text(self):
        super().set_all_text()

        self.WatchlistTitleLabel.setFont(QtGui.QFont("Helvetica",20))#sets font of text
        self.item1NameLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item1Button.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item1WatchlistButton.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item1URLLabel.setFont(QtGui.QFont("Helvetica",9))#sets font of text
        self.item1PriceLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item2URLLabel.setFont(QtGui.QFont("Helvetica",9))#sets font of text
        self.item2NameLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item2PriceLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item2Button.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item2WatchlistButton.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item3URLLabel.setFont(QtGui.QFont("Helvetica",9))#sets font of text
        self.item3NameLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item3PriceLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item3Button.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item3WatchlistButton.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item4URLLabel.setFont(QtGui.QFont("Helvetica",9))#sets font of text
        self.item4NameLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item4PriceLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item4Button.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item4WatchlistButton.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item5NameLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item5PriceLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item5Button.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.item5URLLabel.setFont(QtGui.QFont("Helvetica",9))#sets font of text
        self.item5WatchlistButton.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.PageNumberLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.PreviousPageButton.setFont(QtGui.QFont("Helvetica",16))#sets font of text
        self.NextPageButton.setFont(QtGui.QFont("Helvetica",16))#sets font of text
        self.NoProductsLabel.setFont(QtGui.QFont("Helvetica",36))#sets font of text
        self.NoProductsLabel.setText(self.translate("MainWindow", "No Products On Watchlist"))
        self.NoProductsLabel.hide()
        self.GoToSearchButton.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.GoToSearchButton.setText(self.translate("MainWindow", "Go To GPU Search"))
        self.WatchlistTitleLabel.setText(self.translate("MainWindow", "Watchlist"))
        self.item1Button.setText(self.translate("MainWindow", "Go to Website"))
        self.item2Button.setText(self.translate("MainWindow", "Go to Website"))
        self.item3Button.setText(self.translate("MainWindow", "Go to Website"))
        self.item4Button.setText(self.translate("MainWindow", "Go to Website"))
        self.item5Button.setText(self.translate("MainWindow", "Go to Website"))
        self.item1WatchlistButton.setText(self.translate("MainWindow", "Remove From Watchlist"))
        self.item2WatchlistButton.setText(self.translate("MainWindow", "Remove From Watchlist"))
        self.item3WatchlistButton.setText(self.translate("MainWindow", "Remove From Watchlist"))
        self.item4WatchlistButton.setText(self.translate("MainWindow", "Remove From Watchlist"))
        self.item5WatchlistButton.setText(self.translate("MainWindow", "Remove From Watchlist"))
        self.PreviousPageButton.setText(self.translate("MainWindow", "<"))
        self.NextPageButton.setText(self.translate("MainWindow", ">"))
        self.RefreshButton.setFont(QtGui.QFont("Helvetica",16))#sets font of text)
        self.RefreshButton.setText(self.translate("MainWindow", "Refresh Watchlist"))
        self.SelectSortLabel.setFont(QtGui.QFont("Helvetica",11))#sets font of text
        self.SelectSortLabel.setText(self.translate("MainWindow", "Sort By"))#set text
        self.SortByComboBox.setFont(QtGui.QFont("Helvetica",11))#sets font of text



    def SortOptionChanged(self,option_index): #if sort combo box option changed
        self.USER.sort_watchlist(self.WEBSCRAPER,option_index) #call user sort watchlist method
        self.display_products(self.USER.get_watchlist(),1)  #refresh product list

    def display_products(self,products,page_num): #display products for the given page number
        number_of_products = len(products)
        if number_of_products == 0: #if no products found
            for element in self.WatchlistUIElements:
                element.hide() #hides results UI elements
            self.NoProductsLabel.show()
        else:           
            if number_of_products % 5 == 0: #if divisible by 5
                max_pages = (number_of_products // 5)
            else:
                max_pages = (number_of_products // 5) + 1
            if page_num <= max_pages and page_num >= 1: #checks it is valid page number
                self.page_number = page_num #set page number to new page number
                lower_index = 5 * (page_num-1) #list index of first product to be displyed
                if page_num == max_pages: #if last page
                    items_on_page = number_of_products % 5
                    if items_on_page == 0:
                        items_on_page = 5
                    #list of products to display
                    products_to_display = products[lower_index:lower_index+items_on_page]
                    #adds empty products so nothing displays in remaining rows
                    products_to_display += (5 - items_on_page) * [Product("","","")]
                else:
                    products_to_display = products[lower_index:lower_index+5]
                
                #display product 1 details
                self.item1NameLabel.setText(products_to_display[0].name)
                self.item1URLLabel.setText(products_to_display[0].url)
                if products_to_display[0].price == "": #if price is empty
                    self.item1PriceLabel.setText("")
                    self.item1Button.hide()
                    self.item1WatchlistButton.hide()
                else: #if price is not empty
                    self.item1PriceLabel.setText("£"+str(products_to_display[0].price))
                    self.item1Button.show()
                    self.item1WatchlistButton.show()
                    try: self.item1Button.clicked.disconnect() #remove action from button
                    #open browser window to URL
                    except TypeError: 
                        self.item1Button.clicked.connect(lambda: webbrowser.open(products_to_display[0].url,2))
    
                    self.item1WatchlistButton.setText("Remove From Watchlist")#set text
                    self.item1WatchlistButton.clicked.connect(  #adds remove from watchlist action
                        lambda: self.RemoveFromWatchlistButtonClicked(products_to_display[0]))

                #display product 2 details
                self.item2NameLabel.setText(products_to_display[1].name)
                self.item2URLLabel.setText(products_to_display[1].url)
                if products_to_display[1].price == "": #if price is empty
                    self.item2PriceLabel.setText("")
                    self.item2Button.hide()
                    self.item2WatchlistButton.hide()
                else: #if price is not empty
                    self.item2PriceLabel.setText("£"+str(products_to_display[1].price))
                    self.item2Button.show()
                    self.item2WatchlistButton.show()
                    try: self.item2Button.clicked.disconnect() #remove action from button
                    #open browser window to URL
                    except TypeError: 
                        self.item2Button.clicked.connect(lambda: webbrowser.open(products_to_display[1].url,2))
    
                    self.item2WatchlistButton.setText("Remove From Watchlist")#set text
                    self.item2WatchlistButton.clicked.connect(  #adds remove from watchlist action
                        lambda: self.RemoveFromWatchlistButtonClicked(products_to_display[1]))

                #display product 3 details
                self.item3NameLabel.setText(products_to_display[2].name)
                self.item3URLLabel.setText(products_to_display[2].url)
                if products_to_display[2].price == "": #if price is empty
                    self.item3PriceLabel.setText("")
                    self.item3Button.hide()
                    self.item3WatchlistButton.hide()
                else: #if price is not empty
                    self.item3PriceLabel.setText("£"+str(products_to_display[2].price))
                    self.item3Button.show()
                    self.item3WatchlistButton.show()
                    try: self.item3Button.clicked.disconnect() #remove action from button
                    #open browser window to URL
                    except TypeError: 
                        self.item3Button.clicked.connect(lambda: webbrowser.open(products_to_display[2].url,2))
    
                    self.item3WatchlistButton.setText("Remove From Watchlist")#set text
                    self.item3WatchlistButton.clicked.connect(  #adds remove from watchlist action
                        lambda: self.RemoveFromWatchlistButtonClicked(products_to_display[2]))

                #display product 4 details
                self.item4NameLabel.setText(products_to_display[3].name)
                self.item4URLLabel.setText(products_to_display[3].url)
                if products_to_display[3].price == "": #if price is empty
                    self.item4PriceLabel.setText("")
                    self.item4Button.hide()
                    self.item4WatchlistButton.hide()
                else: #if price is not empty
                    self.item4PriceLabel.setText("£"+str(products_to_display[3].price))
                    self.item4Button.show()
                    self.item4WatchlistButton.show()
                    try: self.item4Button.clicked.disconnect() #remove action from button
                    #open browser window to URL
                    except TypeError: 
                        self.item4Button.clicked.connect(lambda: webbrowser.open(products_to_display[3].url,2))
    
                    self.item4WatchlistButton.setText("Remove From Watchlist")#set text
                    self.item4WatchlistButton.clicked.connect(  #adds remove from watchlist action
                        lambda: self.RemoveFromWatchlistButtonClicked(products_to_display[3]))
                    
                #display product 5 details
                self.item5NameLabel.setText(products_to_display[4].name)
                self.item5URLLabel.setText(products_to_display[4].url)
                if products_to_display[4].price == "": #if price is empty
                    self.item5PriceLabel.setText("")
                    self.item5Button.hide()
                    self.item5WatchlistButton.hide()
                else: #if price is not empty
                    self.item5PriceLabel.setText("£"+str(products_to_display[4].price))
                    self.item5Button.show()
                    self.item5WatchlistButton.show()
                    try: self.item5Button.clicked.disconnect() #remove action from button
                    #open browser window to URL
                    except TypeError: 
                        self.item5Button.clicked.connect(lambda: webbrowser.open(products_to_display[4].url,2))
    
                    self.item5WatchlistButton.setText("Remove From Watchlist")#set text
                    self.item5WatchlistButton.clicked.connect(  #adds remove from watchlist action
                        lambda: self.RemoveFromWatchlistButtonClicked(products_to_display[4]))

                #display page number
                self.PageNumberLabel.setText("Page "+str(self.page_number)+" of "+str(max_pages))
                self.NoProductsLabel.hide()
                for element in self.WatchlistUIElements:
                    element.show() #shows results UI elements

    def RemoveFromWatchlistButtonClicked(self,product):
        self.USER.remove_from_watchlist(product)
        self.DATABASE.save_watchlist(self.USER)
        self.display_products(self.USER.get_watchlist(),self.page_number)

    def GoToSearchButtonClicked(self):
        self.ParentWindow.Current_UI = GPUSearchUI(self.ParentWindow,self.WEBSCRAPER,self.DATABASE,self.USER)

    def RefreshButtonClicked(self):
        self.WEBSCRAPER.refresh_watchlist(self.USER)
        