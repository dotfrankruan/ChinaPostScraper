# China Post Office Scraper

This project contains a Python script to scrape post office information from the official China Post website. It extracts details such as city, county/district, office name, zipcode, and telephone number, and stores them in a SQLite database.

## How it Works

The script (`main.py`) sends requests to the China Post website, iterating through pages of post office listings for a specified province. It then parses the HTML response using BeautifulSoup to extract the relevant data for each office. This data is then inserted into a local SQLite database file named `china_post.db`.

## Requirements

- Python 3
- `requests`
- `beautifulsoup4`

## Setup

1.  **Clone the repository or download the files.**

2.  **Install the required Python packages:**
    ```bash
    pip install requests beautifulsoup4
    ```

## Usage

To run the script, simply execute it from your terminal:

```bash
python3 main.py
```

The script will start fetching the data and storing it in the `china_post.db` file. It will print the details of each post office as it is inserted into the database. The script is currently configured to fetch post offices in Shanghai (province code '上海', city code '3101'). You can modify the `params` dictionary in `main.py` to scrape data for other regions.

## Database Schema

The data is stored in a SQLite database file named `china_post.db`. The database contains a single table named `post_offices` with the following schema:

| Column             | Type    | Description                               |
| ------------------ | ------- | ----------------------------------------- |
| `id`               | INTEGER | Primary Key (auto-incrementing)           |
| `city`             | TEXT    | The city where the post office is located. |
| `county_or_district` | TEXT    | The county or district of the post office. |
| `office_name`      | TEXT    | The name of the post office branch.       |
| `zipcode`          | TEXT    | The postal code for the office's area.    |
| `tel`              | TEXT    | The contact telephone number.             |

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
