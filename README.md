# Scraper for glossaries

A simple web scraper meant to collect terms and definitions. 
It goes through glossary in reverse alphabetical order and for each letter goes 
to all the terms pages and collects definition.

Example glossary structure:
```
letter_Z_definitions/ # Gets a list of urls to definition
├── term_1_definition_page # Scrapes and parses term definition
├── term_2_definition_page 
...
└── term_n_definition_page
 
```
Useful for collecting data for specialized AI Agents.

## Features

- Scraping the glossaries
- Parsing terms definitions and consistently formatting them
- Saving formatted terms into separate .txt files in chosen directory

## Setup

1. Clone the repository
2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` and fill in your values 
   
   ````
   Note: You will need to check the webpage you want to screp with devTools to get appropriate HTML fragments
   ````

## Dependencies

- Python 3.11+
- dotenv
- BeautifulSoup
- requests

## License

MIT
