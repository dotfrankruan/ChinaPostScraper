#!/usr/bin/env python3
from bs4 import BeautifulSoup
import requests
import sqlite3

params = {'community': 'ChinaPostJT',
          'citys': '3101',
          'province': '上海',
          'pos': 0}

base_url = 'https://iframe.chinapost.com.cn/jsp/type/institutionalsite/SiteSearchJT.jsp'
headers = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36'}

pos_increment = 10

def get_city(soup, rpos):
    city = soup.find_all('table')[1].find_all('tr')[1+rpos].find_all('td')[1].text.strip()
    return city

def get_county_or_district(soup, rpos):
    county_or_district = soup.find_all('table')[1].find_all('tr')[1+rpos].find_all('td')[2].text.strip()
    return county_or_district

def get_office_name(soup, rpos):
    office_name = soup.find_all('table')[1].find_all('tr')[1+rpos].find_all('td')[3].text.strip()
    return office_name

def get_zipcode(soup, rpos):
    zipcode = soup.find_all('table')[1].find_all('tr')[1+rpos].find_all('td')[4].text.strip()
    return zipcode

def get_tel(soup, rpos):
    tel = soup.find_all('table')[1].find_all('tr')[1+rpos].find_all('td')[5].text.strip()
    return tel


def fetch_data(params):
    while True:
        try:
            response = requests.get(base_url, params=params, headers=headers)
            soup = BeautifulSoup(response.text, 'html.parser')
            return soup
        except:
            print("Error fetching data, retrying...")
            continue

def setup_database():
    conn = sqlite3.connect('china_post.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS post_offices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT,
            county_or_district TEXT,
            office_name TEXT,
            zipcode TEXT,
            tel TEXT
        )
    ''')
    conn.commit()
    conn.close()

def insert_data(city, county_or_district, office_name, zipcode, tel):
    conn = sqlite3.connect('china_post.db')
    c = conn.cursor()
    c.execute('''
        INSERT INTO post_offices (city, county_or_district, office_name, zipcode, tel)
        VALUES (?, ?, ?, ?, ?)
    ''', (city, county_or_district, office_name, zipcode, tel))
    conn.commit()
    conn.close()

setup_database()
completed = 0
current_pos = params['pos']
while True:
    if current_pos == 9:
        current_pos = 0
        params['pos'] += pos_increment
        print(params)
    soup = fetch_data(params)
    for current_pos in range(10):
        try:
            city = get_city(soup, current_pos)
            county_or_district = get_county_or_district(soup, current_pos)
            office_name = get_office_name(soup, current_pos)
            zipcode = get_zipcode(soup, current_pos)
            tel = get_tel(soup, current_pos)
            insert_data(city, county_or_district, office_name, zipcode, tel)
            print(f"Inserted: {city}, {county_or_district}, {office_name}, {zipcode}, {tel}")
        except IndexError as e:
            if current_pos < 9:
                print("No more data available.\n", e)
                completed = 1
                break
    if completed:
        break
    