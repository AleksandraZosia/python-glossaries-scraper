import requests
from dotenv import load_dotenv
import os
from bs4 import BeautifulSoup

load_dotenv()

def find_all(a_str, sub):
    occ_start = 0
    while True:
        occ_start = a_str.find(sub, occ_start)
        if occ_start == -1: return
        yield occ_start
        occ_start += len(sub)


def get_term(a_href,alph):
    pattern = f'/{alph.lower()}/'
    a_st = a_href.find(pattern)
    return a_href[a_st+len(pattern):]

def extract_term(long_string,start_pattern, end_pattern):
    st = long_string.find(start_pattern)
    end = long_string.find(end_pattern, st)


    return long_string[st + len(start_pattern):end]

def create_file(folder_path, file_name, initial_content=""):
    full_path = os.path.join(folder_path, file_name)
    os.makedirs(folder_path, exist_ok=True)

    with open(full_path, 'w', encoding='utf-8') as file:
        file.write(initial_content)

    print(f"File created: {full_path}")
    return full_path


def append_to_file(folder_path, file_name, new_content):
    full_path = os.path.join(folder_path, file_name)

    with open(full_path, 'a', encoding='utf-8') as file:
        file.write("\n\n" + new_content)

    print(f"Content appended to: {full_path}")


letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N' , 'O', 'P', 'Q', 'R', 'S','T' ,'U', 'V','W', 'X', 'Y', 'Z']
path_to_folder = rf"{os.getenv('FOLDER_PATH')}"


while len(letters)>0:
    letter = letters.pop()
    url = f"{os.getenv('MAIN_URL')}/{letter}/"
    filename = f'{letter.upper()}{os.getenv('FILE_NAME')}'

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
    }
    try:
        response = requests.get(url, headers=headers)
        create_file(path_to_folder, filename)

        print(f"Server responded with: {response.status_code}")
        start =os.getenv("TERMS_LIST_START_PATTERN")
        chunks=[]
        starts =list(find_all(response.text, start))
        for i in range(len(starts)-1):
            if i+1 > len(starts):
                chunks.append(response.text[starts[i]: len(response.text)-1 ])
            else:
                chunks.append(response.text[starts[i]: starts[i+1] ])

        chunk_start_pattern=os.getenv("CHUNK_START_PATTERN")
        chunk_end_pattern=os.getenv("CHUNK_END_PATTERN")

        hrefs =[]
        for long_str in chunks:
            hrefs.append(extract_term(long_str, chunk_start_pattern, chunk_end_pattern))

        terms=[]
        term_def_start=os.getenv("TERM_DEFINITION_START_PATTERN")
        term_def_end=os.getenv("TERM_DEFINITION_END_PATTERN")
        for href in hrefs:
            term = get_term(href,letter)
            try:
                term_response = requests.get(href, headers=headers)
                term_def = extract_term(term_response.text, term_def_start, term_def_end)

                soup = BeautifulSoup(term_def, "html.parser")
                cleaned_text = soup.get_text().strip().replace("\n","")
                append_to_file(path_to_folder, filename, f'{term}: {cleaned_text}')
            except requests.exceptions.RequestException as e:
                print(e)
                break
        print(f"Added all the terms for letter: {letter}")
    except requests.exceptions.RequestException as e:
        print(e)
        break
