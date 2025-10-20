# OKComputer_Instagram Reels Scraper & API

A sophisticated Python-based tool for discovering, analyzing, and exporting Instagram Reels content. This project provides both a Streamlit web application for interactive analysis and a RESTful API for programmatic access.

## Features

- **Smart Content Discovery**: Search Reels by keywords and detect promotional content.
- **Advanced Analytics**: Calculate engagement rates, analyze trends, and rank content.
- **Modern Interface**: A clean, responsive Streamlit app with light/dark modes.
- **RESTful API**: Programmatic access to scraping and data processing services.
- **Flexible Export**: Export data to CSV, Excel (with styling), and JSON.

---

## Installation

### Prerequisites
- Python 3.10 or higher
- `pip` package manager

### Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/OKComputer_Instagram-Reels-Scraper.git
    cd OKComputer_Instagram-Reels-Scraper
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

---

## Usage - Two Ways to Run

You can use this project as an interactive Streamlit application or as a RESTful API.

### 1. Running the Streamlit Web Application

The Streamlit app provides a user-friendly interface for manual scraping and analysis.

```bash
streamlit run app.py
```
After running this command, open your web browser to the URL displayed in the terminal.

### 2. Running the RESTful API

The Flask-based API allows you to integrate the scraping and processing functionalities into your own applications.

**To start the API server:**
```bash
python api.py
```
The API will be available at `http://127.0.0.1:5000`.

---

## API Documentation

### Endpoint: `GET /api/scrap`

Scrapes Instagram Reels for a given hashtag.

-   **URL:** `http://127.0.0.1:5000/api/scrap`
-   **Method:** `GET`
-   **Query Parameters:**
    -   `tag` (string, **required**): The hashtag to search for (e.g., `fashion`).
    -   `limit` (integer, optional, default: `50`): The maximum number of reels to scrape.

**Example cURL Request:**
```bash
curl "http://127.0.0.1:5000/api/scrap?tag=fashion&limit=10"
```

**Example JavaScript `fetch` Request:**
```javascript
const tag = 'technology';
const limit = 20;
const url = `http://127.0.0.1:5000/api/scrap?tag=${tag}&limit=${limit}`;

fetch(url)
    .then(response => {
        if (!response.ok) {
            throw new Error(`HTTP error! Status: ${response.status}`);
        }
        return response.json();
    })
    .then(data => {
        if (data.status === 'ok') {
            console.log('Scraped Reels:', data.data);
            console.log('Total found:', data.count);
        } else {
            console.error('API Error:', data.message);
        }
    })
    .catch(error => console.error('Fetch Error:', error));
```

**Example PHP `cURL` Request:**
```php
<?php
$tag = 'food';
$limit = 15;
$apiUrl = "http://127.0.0.1:5000/api/scrap?tag={$tag}&limit={$limit}";

$ch = curl_init();
curl_setopt($ch, CURLOPT_URL, $apiUrl);
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_setopt($ch, CURLOPT_HEADER, false);

$response = curl_exec($ch);
$httpCode = curl_getinfo($ch, CURLINFO_HTTP_CODE);
curl_close($ch);

if ($httpCode == 200) {
    $data = json_decode($response, true);
    if ($data['status'] == 'ok') {
        echo "Successfully scraped " . $data['count'] . " reels.\n";
        print_r($data['data']);
    } else {
        echo "API Error: " . $data['message'] . "\n";
    }
} else {
    echo "HTTP Error: " . $httpCode . "\n";
    echo "Response: " . $response . "\n";
}
?>
```

### Endpoint: `POST /api/process`

Processes a list of raw reel data to calculate advanced statistics.

-   **URL:** `http://127.0.0.1:5000/api/process`
-   **Method:** `POST`
-   **Request Body:** A JSON object containing a `reels` key, which is a list of reel objects.
    ```json
    {
        "reels": [
            { "video_url": "...", "caption": "...", "likes_count": 1500, "views_count": 100000, ... },
            { "video_url": "...", "caption": "...", "likes_count": 2500, "views_count": 150000, ... }
        ]
    }
    ```

**Example cURL Request:**
```bash
curl -X POST -H "Content-Type: application/json" \
-d '{"reels": [{"likes_count": 100, "views_count": 2000}, {"likes_count": 150, "views_count": 3000}]}' \
http://127.0.0.1:5000/api/process
```

**Example JavaScript `fetch` Request:**
```javascript
const reelsData = {
    reels: [
        { username: '@user1', likes_count: 1200, views_count: 50000, caption: 'Reel 1' },
        { username: '@user2', likes_count: 3400, views_count: 120000, caption: 'Reel 2' }
    ]
};

fetch('http://127.0.0.1:5000/api/process', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(reelsData)
})
.then(response => response.json())
.then(data => {
    if (data.status === 'ok') {
        console.log('Processing Statistics:', data.statistics);
        console.log('Processed Data:', data.processed_data);
    } else {
        console.error('API Error:', data.message);
    }
})
.catch(error => console.error('Fetch Error:', error));
```

---

## Ethical Considerations

-   **Public Data Only**: This tool scrapes only publicly available content.
-   **Rate Limiting**: Respects platform resources with built-in delays.
-   **User Privacy**: No personal data is stored or tracked.
-   This tool is for educational and research purposes only. Always respect Instagram's Terms of Service.

## License
This project is licensed under the MIT License. See the `LICENSE` file for details.
