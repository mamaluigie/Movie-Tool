#### TV Show Search

This is a program that utilizes the moviedb.org api to fetch different details about tv shows and movies.

Some different features about this program include the random tv show selection, search, similar, and list functionalities.


### Commands 

- search  

        (python tv-show-search.py search): 

        Takes flags --show/-s 

        Gives a brief description of the show or movie and when the tv-show/movie came out

        example: 

        python .\tv-show-search.py search -s "south park"

        *Must put show/movie in quotes*

- random
        (python tv-show-search.py random)

        Takes flags --show/-s

        Useful tool that chooses a random episode from any tv show choosing a random episode out of all of the seasons and episodes and displays it showing what season and episode was chosen. This is useful if you have already watched an entire series and want to watch a random episode and want to have displayed the season and episode number for lookup.

        - list
        (python tv-show-search.py list)

        takes flags --show/-s

        Tool that lists the entire episode list with season and episode name in case you want to manually go through and choose one for watching.

- similar

        (python tv-show-search.py similar)


        takes flags --show/-s

        If you need help choosing a tv series you can search for similar shows with descriptions for each.