from WebScraper import WebScraper #import WebScraper class from Webscraper module
from UserInterface import Window #import Window class from UserInterface module
from Database import Database #import Database class from Database module

WEBSCRAPER = WebScraper() #instantiate a WebScraper object
DATABASE = Database() #instantiate and connect to database
window = Window(WEBSCRAPER,DATABASE) #instantiate the GUI window class
DATABASE.quit() #close database connection

#add to watchlist button
#change password screen
#watchlist screens