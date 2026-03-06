import requests
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s:%(message)s')
INDEX_URL = 'https://spa1.scrape.center/api/movie/?limit={limit}&offset={offset}'

def scrape_api(url):
    '''处理JSON接口'''
    logging.info('scraping %s...', url)
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        logging.error('get invalid status code %s while scraping %s',
                      response.status_code, url)
    except requests.RequestException:
        logging.error('error occurred while scraping %s', url,
                      exc_info=True)

LIMIT = 10

def scrape_index(page):
    '''爬取列表页'''
    url = INDEX_URL.format(limit = LIMIT, offset=LIMIT * (page - 1))
    return scrape_api(url)

DETAIL_URL = 'https://spa1.scrape.center/api/movie/{id}'

def scrape_detail(id):
    '''爬取详情页'''
    url = DETAIL_URL.format(id=id)
    return scrape_api(url)

import json
from os import makedirs
from os.path import exists

RESULTS_DIR = 'ajaxResults'
exists(RESULTS_DIR) or makedirs(RESULTS_DIR)

def save_data(data):
    name = data.get('name')
    data_path = f'{RESULTS_DIR}/{name}.json'
    with open(data_path, 'w', encoding='utf-8') as file:
         file.write(json.dumps(data, indent=2, ensure_ascii=False))


TOTAL_PAGE = 10

def main():
    for page in range(1, 2): #TOTAL_PAGE + 1):
        index_data = scrape_index(page)
        
        for item in index_data.get('results'):
            id = item.get('id')
            detail_data = scrape_detail(id)
            logging.info('detail data %s', detail_data)
            logging.info('save data to json file')
            save_data(detail_data)
            logging.info('data saved successfully')

if __name__ == '__main__':
    main()
