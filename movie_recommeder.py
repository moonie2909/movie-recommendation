movies = {
    "inception":{"genre":"Sci-Fi","rating":7.9},
    "Avengers":{"genre":"Action,"rating":8.4},
                "Coco":{"genre":"Animation","rating":8.4}}
    mylist=[]

def add_movie():
name=input("Movie name:")
if name in movies:print("Already in list.")else:
    genre = input("Genre: ")rating=
    float(input("Rating:"))movies[name] ={"genre":genre,"rating":rating}
    print("Added.")

def remove_movie():
    name = input("Movie name to delte:")
    if name in movies del movies[name] 
    print("Deleted.")
else:
print("Not found.")

def search_movie(word):
    found[]
    for m in movies:
        if word.lower() in
        m.lower():
            found.append(m)
            return found

def recommend(genre):
    rec = []
    total = 0
    count = 0
    for m in movies:
        if movies[m]["genre"].lower() == genre.lower():
            rec.append(m)
            total = total + movies[m]["rating"]
            count = count + 1
    if count > 0:
        avg = total / count
    else:
        avg = 0
    return rec, avg


def watchlist():
    print("1. Add")
    print("2. Remove")
    print("3. Show")
    op = input("Choice: ")
    if op == "1":
        m = input("Movie name: ")
        if m in movies:
            mylist.append(m)
            print("Saved.")
        else:
            print("Movie not in list.")
    elif op == "2":
        m = input("Movie name: ")
        if m in mylist:
            mylist.remove(m)
            print("Removed.")
        else:
            print("Not in your list.")
    elif op == "3":
        print(mylist)
    else:
        print("Wrong choice.")


while True:
    print("\n1. Show all movies")
    print("2. Add movie")
    print("3. Remove movie")
    print("4. Search movie")
    print("5. Recommend by genre")
    print("6. Watchlist")
    print("7. Exit")

    ch = input("Enter choice: ")

    if ch == "1":
        for m in movies:
            print(m, movies[m]["genre"], movies[m]["rating"])
    elif ch == "2":
        add_movie()
    elif ch == "3":
        remove_movie()
    elif ch == "4":
        w = input("Search word: ")
        res = search_movie(w)
        print(res)
    elif ch == "5":
        g = input("Enter genre: ")
        r, a = recommend(g)
        print("Movies:", r)
        print("Average rating:", a)
    elif ch == "6":
        watchlist()
    elif ch == "7":
        break
    else:
        print("Invalid.")
