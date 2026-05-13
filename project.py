import requests
import random
import re

def main():
    response = requests.get("https://kglw.net/api/v2/albums.JSON")
    response.raise_for_status()
    u = response.json()
    songs = [item['song_name'] for item in u['data'] if item.get('artist_id') == 1]
    unique_songs = sorted(list(set(songs)))
    for i in unique_songs:
        if i.startswith('<'):    # accounting for the weirdly inputted stoned mullet duplicate
            unique_songs.remove(i)

    words = []
    for song in unique_songs:
        items = re.split(r"[\s\-/=$]+", song)
        for word in items:
            words.append(word)
    words = [re.sub(r"[().,?!']", '', word) for word in words]
    numbers = list(set([word for word in words if word.isdigit() and len(word) >1 or word in ['III', 'b741', '22b', '10th']]))   #getting the 'end numbers'
    words = [word for word in words if len(word) > 2 and word.lower() not in ['Oh,'] and word not in numbers]   #words longer than 2 letters + not including weird format word
    words = list(set(words))

    num_names = get_preference_num_names()
    num_end = get_preference_num_end()
    nuclear_fusion(words,numbers, num_names, num_end)


def get_preference_num_names():
    print("Welcome to Nuclear Fusernames! This is a program that generates usernames from songs from the band King Gizzard and the Lizard Wizard!")
    while True:
        try:
            num_names = input("Enter the number of fusernames you want to generate (<= 100): ")
            if num_names.isdigit() and int(num_names) <= 100:
                return num_names
            elif not num_names.isdigit() or int(num_names) > 100:
                raise ValueError
            else:
                raise ValueError
        except ValueError:
            pass


def get_preference_num_end():
    while True:
        try:
            num_end = input("Would you like a gizzard-themed number at the end of your fusername(s)? (y/n) ")
            if num_end.lower() == 'y':
                return num_end

            elif num_end.lower() == 'n':
                return num_end

            else:
                raise ValueError
        except ValueError:
            pass

def nuclear_fusion(words, numbers, num_names, num_end):
    print("\nNuuuuuuuuuucleaaaaaaarrrr Fuuuuuuuuusioooooooooonnnn!!!")
    print("Your Nuclear Fusernames are:\n")
    for _ in range(int(num_names)):
        if num_end == 'y':
            print(random.choice(words) + '_' + random.choice(words) + random.choice(numbers))
        else:
            print(random.choice(words) + '_' + random.choice(words))

if __name__ == "__main__":
    main()
