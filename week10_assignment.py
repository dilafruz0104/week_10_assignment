def organize_books(reading_log):
    readings = {}
    for info in reading_log:
        Genre,BookTitle,PageCount = info.split(",")
        PageCount = int(PageCount)
        if Genre in readings:
           readings[Genre].append((BookTitle, PageCount))
        else:
            readings[Genre] = [(BookTitle, PageCount)]
    return readings

def print_genre_stats(library_dict):
    for genre in library_dict:
        total_pages = 0
        for book in library_dict[genre]:
            pages = book[1]
            total_pages += pages
        print(f"{genre}: {total_pages} pages total")
        


reading_log = [
    "Fantasy,The Hobbit,310",
    "SciFi,Dune,412",
    "Fantasy,Harry Potter,223",
    "Mystery,Sherlock Holmes,300",
    "SciFi,Ender's Game,324",
    "Fantasy,The Alchemist,160"
]
library = organize_books(reading_log)
print_genre_stats(library)