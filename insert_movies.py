import sqlite3

conn = sqlite3.connect("movies.db")
cursor = conn.cursor()

movies = [

    ("Jawan",
     "Action",
     "Hindi",
     "2h 49m",
     260),


    ("Pathaan",
     "Action",
     "Hindi",
     "2h 26m",
     240),


    ("Tiger 3",
     "Action",
     "Hindi",
     "2h 36m",
     280),


    ("Animal",
     "Action",
     "Hindi",
     "3h 24m",
     300),


    ("Brahmastra",
     "Fantasy",
     "Hindi",
     "2h 47m",
     250),


    ("Bhool Bhulaiyaa 3",
     "Comedy Horror",
     "Hindi",
     "2h 38m",
     260),


    ("Stree 2",
     "Horror Comedy",
     "Hindi",
     "2h 29m",
     240),


    ("Gadar 2",
     "Action Drama",
     "Hindi",
     "2h 50m",
     220),


    ("Dunki",
     "Drama Comedy",
     "Hindi",
     "2h 41m",
     230),


    ("12th Fail",
     "Drama",
     "Hindi",
     "2h 27m",
     200),


    ("Rocky Aur Rani Kii Prem Kahaani",
     "Romance Drama",
     "Hindi",
     "2h 48m",
     250),


    ("Jugjugg Jeeyo",
     "Comedy Drama",
     "Hindi",
     "2h 28m",
     220),


    ("Kantara",
     "Action Thriller",
     "Kannada",
     "2h 28m",
     260),


    ("KGF Chapter 2",
     "Action",
     "Kannada",
     "2h 48m",
     280),


    ("RRR",
     "Action Drama",
     "Telugu",
     "3h 07m",
     300),


    ("Pushpa 2",
     "Action",
     "Telugu",
     "3h 20m",
     300),


    ("Salaar",
     "Action",
     "Telugu",
     "2h 55m",
     270),


    ("Kalki 2898 AD",
     "Sci-Fi",
     "Telugu",
     "3h 01m",
     320),


    ("Leo",
     "Action",
     "Tamil",
     "2h 44m",
     260),


    ("Jailer",
     "Action",
     "Tamil",
     "2h 48m",
     250)

]

cursor.executemany(
    "INSERT INTO movies(name,genre,language,duration,price) VALUES(?,?,?,?,?)",
    movies
)

conn.commit()
conn.close()

print("Movies Added Successfully")