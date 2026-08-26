from bs4 import BeautifulSoup
import cloudscraper
print("Extracting data fromm the website to find the 100 top best movies of all time")
url = "https://www.empireonline.com/movies/features/best-movies-2/"
cloudscraper_object = cloudscraper.create_scraper()
html_code = cloudscraper_object.get(url)
html_code = html_code.text
soup = BeautifulSoup(html_code,"html.parser")
list = soup.select("h2 strong")
number = []
films = []
for item in list:
    if ")" in str(item.text):
        continue
    else:
        list.remove(item)


index = -1
for item in list:
    with open("100_best_movies.txt", "a") as file:
        file.write(f"{list[index].text}\n")
    index -= 1

