import requests
import pdb
import json
import click    

@click.group()
def main():
    pass

@main.command()  # @cli, not @click!
@click.option("--genre", "-g", type=click.Choice([x['name'] for x in requests.get('https://api.themoviedb.org/3/genre/movie/list?api_key=***REMOVED***&language=en-US').json()['genres']]))
def genre(genre):

    # getting list of all genres
    genres = [x['name'] for x in requests.get('https://api.themoviedb.org/3/genre/movie/list?api_key=***REMOVED***&language=en-US').json()['genres']]
    genre_ids = [x['id'] for x in requests.get('https://api.themoviedb.org/3/genre/movie/list?api_key=***REMOVED***&language=en-US').json()['genres']]

    if genre in genres:
        genre_id = genre_ids[genres.index(genre)]
        movie_list = []
        page_number = 1
        while len(movie_list) < 20:
            for movie in requests.get(f'https://api.themoviedb.org/3/movie/top_rated?api_key=***REMOVED***&language=en-US&page={page_number}').json()['results']:
                if genre_id in movie['genre_ids']:
                    movie_list.append(movie)
                page_number += 1 
        for movie in movie_list:
            click.echo(f'--------------------')
            click.echo(f'{movie["title"]}')
            click.echo(f'{movie["release_date"]}')
            click.echo(f'{movie["vote_average"]}')
            click.echo(f'{movie["overview"]}')
        click.echo(f'--------------------')
        # ['adult', 'backdrop_path', 'genre_ids', 'id', 'original_language', 'original_title', 'overview', 'popularity', 'poster_path', 'release_date', 'title', 'video', 'vote_average', 'vote_count'
    else:

        click.echo('You Entered an incorrect genre. The genres that you can choose are.')
        for genre in genres:
            click.echo(f'{genre}')

if __name__ == '__main__':
    main()
