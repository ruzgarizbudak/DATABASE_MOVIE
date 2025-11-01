import sqlite3 
con = sqlite3.connect("tutorial.db") # veri tabanına bağlantı, eğer veri tabanı yoksa dosya oluşturulacaktır.
cur = con.cursor()
#cur.execute("CREATE TABLE movie(title, year, score)")
cur.execute("""
    INSERT INTO movie VALUES
        ('Monty Python and the Holy Grail', 1975, 8.2),
        ('And Now for Something Completely Different', 1971, 7.5),
        ('Kodland', 2025, 9.9),
        ('Lord Of Rings', 2000, 10),
        ('Inception', 2010, 8.8),
        ('Interstellar', 2014, 8.6),
        ('The Matrix', 1999, 8.7),
        ('The Dark Knight', 2008, 9.0),
        ('Pulp Fiction', 1994, 8.9),
        ('Forrest Gump', 1994, 8.8),
        ('Fight Club', 1999, 8.8),
        ('The Shawshank Redemption', 1994, 9.3),
        ('The Godfather', 1972, 9.2),
        ('The Godfather: Part II', 1974, 9.0),
        ('The Lord of the Rings: The Return of the King', 2003, 9.0),
        ('The Lion King', 1994, 8.5),
        ('Gladiator', 2000, 8.5),
        ('Avengers: Endgame', 2019, 8.4),
        ('Spider-Man: No Way Home', 2021, 8.3)
""")

con.commit()

for row in cur.execute("SELECT year, title FROM movie ORDER BY year"):
    print(row)
con.close()