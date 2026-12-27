import time
import requests
import json
import pandas


def download_words() -> str:

    date_range = pandas.date_range('1/1/2027', '12/31/2030')

    read_file = open("wordlist.txt", "r")
    write_file = open("v2_(winter27)/dictionary_wordlist.json", "w")
    file_lines = read_file.read().splitlines()
    dictionary = []
    for index, file_line in enumerate(file_lines):
        try:
            url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{file_line}"
            response = requests.get(url)
            data = response.json()

            dictionary_item = {}
            dictionary_item["date"] = date_range[index].date().strftime("%Y-%m-%d")

            dictionary_item["word"] = data[0]["word"]
            dictionary_item["meanings"] = []
            meanings = data[0]["meanings"]
            for meaning in meanings:
                dictionary_meaning = {}
                dictionary_meaning["part_of_speech"] = meaning["partOfSpeech"]
                definitions = meaning["definitions"]
                # Remove extra synonyms/antonyms tag -- these get aggregated into the higher level synonyms and antonyms. 
                # TODO: Is it worth keeping these per definition rather than aggregating? Could be helpful for displaying hints rather than only aggregating
                for definition in definitions:
                    del definition["synonyms"]
                    del definition["antonyms"]
                dictionary_meaning["definitions"] = definitions
                dictionary_meaning["synonyms"] = meaning["synonyms"]
                dictionary_meaning["antonyms"] = meaning["antonyms"]

                dictionary_item["meanings"].append(dictionary_meaning)


            dictionary.append(dictionary_item)
        except Exception as e:
            print("an error occurred with index and word:", index, file_line, e) 

    write_file.write(json.dumps(dictionary))
    write_file.close()
    print(json.dumps(dictionary))
    return "success"


download_words()
