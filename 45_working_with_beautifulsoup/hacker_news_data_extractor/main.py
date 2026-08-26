from bs4 import BeautifulSoup
import requests
def get_data():
    response = requests.get(url="https://news.ycombinator.com/show")
    website = response.text
    website = BeautifulSoup(website, "html.parser")
    all_anchor_tags = website.find_all(class_="titleline")
    links = []
    titles = []
    for a in all_anchor_tags:
        a_tag = a.find("a")
        link = a_tag.get("href")
        title = a_tag.string
        titles.append(title)
        links.append(link)
    print_web_data(titles,links)


def print_web_data(titles,links):
    for index,(title,link) in enumerate(zip(titles,links),start=1):
        print(f"{index}.{title}")
        print(f"link:{link}")
        print("\n")


print("Welcome to the hacker-news web extractor")
get_data()



