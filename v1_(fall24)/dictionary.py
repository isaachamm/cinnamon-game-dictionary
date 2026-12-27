import time
import requests
import json
import pandas


def download_words() -> str:

    date_range = pandas.date_range('9/9/2024', '6/6/2027')

    read_file = open("wordlist_long.txt", "r")
    write_file = open("dictionary.json", "w")
    file_lines = read_file.read().splitlines()
    dictionary = []
    for index, file_line in enumerate(file_lines):
        time.sleep(1)
        try:
            url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{file_line}"
            response = requests.get(url)
            data = response.json()

            dictionary_item = {}
            dictionary_item["date"] = date_range[index].date().strftime("%Y-%m-%d")

            word = data[0]["word"]
            dictionary_item["word"] = word
            meanings = data[0]["meanings"]
            for meaning in meanings:
                part_of_speech = meaning["partOfSpeech"]
                dictionary_item["part_of_speech"] = part_of_speech
                definitions = meaning["definitions"]
                # Remove extra synonyms/antonyms tag (i.e., data cleaning)
                for definition in definitions:
                    del definition["synonyms"]
                    del definition["antonyms"]
                dictionary_item["definitions"] = definitions
                synonyms = meaning["synonyms"]

                # Have to clean synonyms of duplicates and multiple words to simplify game
                synonyms_set = set()
                for synonym in synonyms:
                    if " " not in synonym:
                        synonyms_set.add(synonym)
                dictionary_item["synonyms"] = list(synonyms_set)
                dictionary.append(dictionary_item)
        except:
            print("an error occurred with index and word:", index, file_line) 

    write_file.write(json.dumps(dictionary))
    write_file.close()
    print(json.dumps(dictionary))
    return "success"


download_words()
