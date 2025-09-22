import click
import requests
import pdb
import random
import json
import urllib.parse
import webbrowser

@click.group()
def main():
    pass

@main.command(name="list")
@click.option("--show", "-s", required=True)
@click.option("--number", "-n", default=0, required=False)
def list_episodes(show, number):
    """
    test
    """
    query = urllib.parse.quote(show)

    # pulling the first result for a search for the query above
    r = random.SystemRandom()
    api_key = '***REMOVED***'
    id_number = requests.get(f'https://api.themoviedb.org/3/search/tv?api_key={api_key}&language=en-US&page=1&query={query}&include_adult=false').json()['results'][number]['id']
    response = requests.get(f'https://api.themoviedb.org/3/tv/{id_number}?api_key={api_key}&language=en-US')
    num_of_episodes = int(response.json()["number_of_episodes"])
    num_of_seasons = int(response.json()["number_of_seasons"])

    # loop through seasons
    rand = r.randint(1,num_of_episodes)
    counter = 1
    for i in range(1, num_of_seasons + 1):
        print("-------------------------------------")
        # loop through episodes
        season_date = requests.get(f'https://api.themoviedb.org/3/tv/{id_number}/season/{i}?api_key=***REMOVED***&language=en-US').json()['air_date']
        print(f'Season Date: {season_date}')
        for e in requests.get(f'https://api.themoviedb.org/3/tv/{id_number}/season/{i}?api_key=***REMOVED***&language=en-US').json()['episodes']:
            if counter == rand:
                rand_episode = e
            print(f'Season {i}: Episode:({e["episode_number"]}) total:({counter}) {e["name"]}')
            counter += 1
    print("-------------------------------------")
    print(f'Name of the show queried: {response.json()["name"]}')
    print(f'Number of Seasons: {num_of_seasons}')
    print(f'Number of Episodes: {num_of_episodes}')

    # for the random episode
    print(f'Total Random Episode Number: {rand}')
    name = rand_episode['name']
    season = rand_episode['season_number']
    episode = rand_episode['episode_number']
    print(f'Episode Name: {name} | Season: ({season}) Episode: ({episode})')
    print(id_number)

@main.command(name="random")
@click.option("--show","-s", required=True)
@click.option("--number", "-n", default=0, required=False)
def random_episode(show, number):
    """
    test
    """
    query = urllib.parse.quote(show)

    # pulling the first result for a search for the query above
    r = random.SystemRandom()
    api_key = '***REMOVED***'
    id_number = requests.get(f'https://api.themoviedb.org/3/search/tv?api_key={api_key}&language=en-US&page=1&query={query}&include_adult=false').json()['results'][number]['id']
    response = requests.get(f'https://api.themoviedb.org/3/tv/{id_number}?api_key={api_key}&language=en-US')
    num_of_episodes = int(response.json()["number_of_episodes"])
    num_of_seasons = int(response.json()["number_of_seasons"])

    # find the season and episode
    # loop through seasons
    rand = r.randint(1,num_of_episodes)
    counter = 1
    for i in range(1, num_of_seasons + 1):
        # loop through episodes
        season_date = response.json()["seasons"][i - 1]['air_date']
        for e in requests.get(f'https://api.themoviedb.org/3/tv/{id_number}/season/{i}?api_key=***REMOVED***&language=en-US').json()['episodes']:
            if rand == counter:
                break
            counter += 1
        if rand == counter:
            break

    print(f'Name of the show queried: {response.json()["name"]}')
    print(f'Number of Seasons: {num_of_seasons}')
    print(f'Number of Episodes: {num_of_episodes}')
    print(f'Random Episode: Season {e["season_number"]} Episode {e["episode_number"]}')
    print(f'Total Random Episode Number: {rand}')
    print(f'Episode Name: {e["name"]}')
    print(id_number)


@main.command()
@click.option("--show", "-s", required=True)
def search(show):
    query = urllib.parse.quote(show)
    api_key = '***REMOVED***'

    search_list = requests.get(f'https://api.themoviedb.org/3/search/tv?api_key={api_key}&language=en-US&page=1&query={query}&include_adult=false').json()['results']

    counter = 0
    for x in search_list:
        if "first_air_date" in x.keys():
            print("-------------------------------")
            print(f'[{counter}] {x["first_air_date"]}| Name:{x["name"]}\nOverview: {x["overview"]}')
        counter += 1
    print("-------------------------------")
    return search_list

@main.command()
@click.option("--show", "-s", required=True)
@click.option("--number", "-n", default=0, required=True)
def similar(show, number):
    api_key = '***REMOVED***'
    query = urllib.parse.quote(show)

    tv_id = requests.get(f'https://api.themoviedb.org/3/search/tv?api_key={api_key}&language=en-US&page=1&query={query}&include_adult=false').json()['results'][number]['id']
    suggestions = requests.get(f'https://api.themoviedb.org/3/tv/{tv_id}/similar?api_key={api_key}&language=en-US&page=1').json()
    for show in suggestions['results']:
        print("-------------------------------")
        print(f'Name: {show["name"]}')
        print(f'Overview: {show["overview"]}')
    print("-------------------------------")
#    https://api.themoviedb.org/3/tv/{tv_id}/similar?api_key=<<api_key>>&language=en-US&page=1

if __name__ == '__main__':
    main()
    
