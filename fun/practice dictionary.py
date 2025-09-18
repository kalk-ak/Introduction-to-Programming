music = {
    'Pink Floyd': {
        'The Dark Side of the Moon': {
            'songs': [ 'Speak to Me', 'Breathe', 'On the Run', 'Money'],
            'year': 1973,
            'platinum': True
        },
        'The Wall': {
            'songs': [ 'Another Brick in the Wall', 'Mother', 'Hey you'],
            'year': 1979,
            'platinum': True
        }
    },
    'Justin Bieber': {
        'My World':{
            'songs': ['One Time', 'Bigger', 'Love Me'],
            'year': 2010,
            'platinum': True
        }
    }
}

user_input = input('Input artist name or input exit to stop.\n>>> ')


while user_input != 'exit':
    
    if user_input not in music:
        music[user_input] = {}
        album_name = input('what is the name of the album you are wishing to add?\n>>>')
        songs = input('list the songs seperated by a comma (,).\n>>>').strip().split(',')
        
        while True:
            try:             
                year = int(input('what year did the album come out?\n>>>'))
                while not (1800 < year < 2024):
                        print('wrong input')
                        year = int(input('what year did the album come out?\n>>>'))
                break
            except ValueError:
                 print('Wrong input')

        while True:
                store = input('Did the album hit platinum?\n>>>').strip().lower()
                if store in ['yes', 'no']:
                    platinumed = store == 'yes'
                    break
                else:
                    print('wrong input. Input yes or no.')

        
        music[user_input][album_name] = {
                'songs': songs,
                'year': year,
                'platinum': platinumed
                }
        print(music)
        user_input = input('Input artist name or input exit to stop.\n>>> ')

    else:
         print('artis already exists.')


