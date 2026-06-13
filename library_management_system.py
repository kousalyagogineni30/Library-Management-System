import csv
books =[]
try:
    with open("books.csv", "r") as file:
        reader = csv.reader(file)
        for row in reader:
            books.append(row)
except FileNotFoundError:
    pass
while True:
    print("\n====Library Management System====")
    print("1.Add Book")
    print("2.View Books")
    print("3.Search Book")
    print("4.Delete Book")
    print("5.Issue Book")
    print("6.Return Book")
    print("7.Exit")
    choice=input("Enter your choice:")
    if choice == "1":
        book_name = input("Enter Book Name:")
        author = input("Enter Author Name:")
        books.append([book_name,author])
        with open("books.csv", "a", newline="") as file:
             writer = csv.writer(file)
             writer.writerow([book_name,author])
        print("Book Added Successfully!")
    elif choice == "2":
        print("\nBook List")
        if len(books)==0:
            print("No Books Available")
        else:
            for book in books:
                print("Book:",book[0],"|Author:",book[1])
    elif choice=="3":
        search_book = input("Enter Book Name to Search: ")
        found = False
        for book in books:
            if book[0].lower() == search_book.lower():
                     print("Book Found!")
                     print("Book Name:",book[0])
                     print("Author:",book[1])
                     found = True
                     break
            if found == False:
                 print("Book Not Found")
    elif choice == "4":
         delete_book = input("Enter Book Name to Delete: ")
         found = False
         for book in books:
              if book[0].lower() == delete_book.lower():
                   books.remove(book)
                   print("Book Deleted Successfully!")
                   found = True
                   break
         if found == False:
              print("Book Not Found")
    elif choice == "5":
         issue_book = input("Enter Book Name to Issue: ")
         found = False
         for book in books:
              if book[0].lower() == issue_book.lower():
                   print("Book Issued Successfully!")
                   found = True
                   break
         if found == False:
              print("Book Not Found")
    elif choice == "6":
         return_book = input("Enter Book Name to Return: ")
         found = False
         for book in books:
              if book[0].lower() == return_book.lower():
                   print("Book Returned Successfully!")
                   found = True
                   break
         if found == False:
             print("Book Not Found")
    elif choice == "7":
        print("Thank You!")
        break
    else:
        print("Invalid Choice")


































































































































































































