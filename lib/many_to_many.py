from datetime import datetime

class Author:
    #the list of all authors
    all = []
    def __init__(self, name):
        self.name = name
        Author.all.append(self)
        
    def contracts(self):
        #the method should return a list of all the contracts that belong to this author
        return [contract for contract in Contract.all if contract.author == self]
        
    def books(self):
        #the method should return a list of all the books that belong to this author
        return [contract.book for contract in self.contracts()]

#the method should take in a book, date, and royalties and create a new contract that belongs to this author
    def sign_contract(self, book, date, royalties):
        new_contract = Contract(self, book, date, royalties)
        return new_contract
    
    def total_royalties(self):
        #get the list of royalties from the author's contracts
        all_royalties = [contract.royalties for contract in self.contracts()]
        #return the sum 
        return sum(all_royalties)


class Book:
    #the list of all books
    all = []
    def __init__(self, title):
        self.title = title
        Book.all.append(self)
        
    def contracts(self):
        all_contracts = Contract.all
        #the method should return a list of all the contracts that belong to this book
        return [c for c in all_contracts if c.book == self]
    
    def authors(self):
        all_contracts = Contract.all
        #the method should return a list of all the authors that belong to this book
        return [c.author for c in all_contracts if c.book == self]
        

#this class joins the relationship between books and authors
class Contract:
    #the list of all contracts
    all = []
    def __init__(self,author, book, date, royalties):
        self.book = book
        self.author = author
        self.date = date
        self.royalties = royalties
        Contract.all.append(self)
    
    #properties are for getting the values and setters are for setting the values, they are used to validate the data before it is set
    @property
    def author(self):
        return self._author
    @author.setter
    def author(self, value):
        if not isinstance(value, Author):
            raise Exception
        self._author = value
        
    @property
    def book(self):
        return self._book
    @book.setter
    def book(self, value):
        if not isinstance(value, Book):
            raise Exception
        self._book = value
        
    @property
    def date(self):
        return self._date
    
    @date.setter
    def date(self, value):
        if isinstance(value, datetime):
           self._date = value
        #the method should take in a string and check if it is in the correct format, if it is then set the date to that string, if not then raise an error
        if isinstance(value, str):
            try:
                datetime.strptime(value, "%m/%d/%Y")
                self._date = value
            except ValueError:
                raise ValueError("Date must be in MM/DD/YYYY format")
        else:
            raise TypeError("Date must be a string or datetime object")
        
    @property
    def royalties(self):
        return self._royalties
    
    @royalties.setter
    def royalties(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("Royalties must be a number")
        if value < 0:
            raise ValueError("Royalties cannot be a negative number")
        self._royalties = value
    
    #the method should take in a date and return a list of all the contracts that were signed on that date
    @classmethod        
    def contracts_by_date(cls, search_date):
        return [contract for contract in cls.all if contract.date == search_date]