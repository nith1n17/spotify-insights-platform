# 🎵 Spotify Insights Platform

A full-stack Spotify Album Analytics Platform that extracts album metadata using the Spotify Web API, processes and stores the data in a MySQL database through an ETL pipeline, performs SQL-based analytics, and presents interactive visualizations using Streamlit and Plotly.

---

## 📖 Overview

Spotify Insights Platform is a data analytics application built to demonstrate API integration, data engineering principles, SQL analytics, and dashboard development.

The application accepts any public Spotify Album URL and automatically:

- Connects to the Spotify Web API
- Extracts album and track metadata
- Cleans and transforms the retrieved data
- Stores structured data in a MySQL database
- Executes analytical SQL queries
- Displays interactive insights through a Streamlit dashboard

This project was designed as an end-to-end demonstration of a modern data analytics workflow.

---

# 🚀 Features

### Spotify API Integration

- Fetch album metadata
- Fetch track information
- Extract artist information
- Retrieve album artwork
- Access Spotify external links

---

### ETL Pipeline

The project follows a complete Extract → Transform → Load workflow.

**Extract**

- Retrieve album information from Spotify API
- Retrieve track metadata

**Transform**

- Clean API responses
- Convert duration from milliseconds to minutes
- Normalize album and track information

**Load**

- Store album metadata in MySQL
- Store track metadata in MySQL
- Maintain relationships using Album IDs

---

### SQL Analytics

The platform performs analytical queries on stored data instead of relying solely on the API response.

Current analytics include:

- Total Album Runtime
- Average Track Duration
- Longest Track
- Shortest Track
- Explicit Track Percentage

These metrics are calculated using SQL queries executed against the stored dataset.

---

### Interactive Dashboard

Built using Streamlit and Plotly.

Dashboard includes:

- Album Overview
- Album Artwork
- Album Metadata
- Runtime Metrics
- Track Duration Bar Chart
- Explicit vs Clean Track Distribution
- Album Summary
- Interactive Track Table

---

# 🏗 Project Architecture

```
                    Spotify Album URL
                            │
                            ▼
                 Spotify Web API (Spotipy)
                            │
                            ▼
                 Data Extraction Layer
                            │
                            ▼
                 Data Transformation
                            │
                            ▼
                    MySQL Database
                     (Albums & Tracks)
                            │
                            ▼
                 SQL Analytics Engine
                            │
                            ▼
          Streamlit Interactive Dashboard
```

---

# 📂 Project Structure

```
spotify-insights-platform/

│
├── src/
│   ├── app.py
│   ├── services.py
│   ├── spotify_api.py
│   ├── analytics.py
│   ├── database.py
│   ├── etl.py
│   ├── config.py
│   └── main.py
│
├── data/
│
├── notebooks/
│
├── schema.sql
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

---

# 🗄 Database Design

## Albums Table

Stores album-level metadata.

| Column |
|----------|
| Album ID |
| Album Name |
| Artist Name |
| Release Date |
| Release Year |
| Album Type |
| Label |
| Total Tracks |
| Album Cover URL |
| Spotify URL |

---

## Tracks Table

Stores individual track information.

| Column |
|----------|
| Track ID |
| Album ID |
| Track Name |
| Track Number |
| Duration (Minutes) |
| Explicit |

The relationship between both tables is maintained using **Album ID**.

---

# 📊 Analytics Performed

The application computes the following insights:

### Album Runtime

Calculates the total runtime by summing the duration of all tracks.

---

### Average Track Length

Determines the mean duration of tracks within an album.

---

### Longest Track

Identifies the longest song based on duration.

---

### Shortest Track

Identifies the shortest song within the album.

---

### Explicit Track Percentage

Calculates the percentage of explicit tracks using SQL aggregation.

---

# 📈 Dashboard Components

The Streamlit dashboard contains:

- Album Cover
- Album Metadata
- Runtime Metrics
- Interactive Plotly Charts
- Album Summary
- Track Information Table
- Spotify Album Link

---

# ⚙ Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Backend Development |
| Streamlit | Dashboard |
| Spotipy | Spotify API Integration |
| MySQL | Database |
| SQL | Analytics |
| Pandas | Data Processing |
| NumPy | Numerical Computation |
| Plotly | Interactive Visualizations |

---

# 🔄 Workflow

```
User enters Album URL
          │
          ▼
Spotify API Request
          │
          ▼
Receive JSON Response
          │
          ▼
Transform Data
          │
          ▼
Store in MySQL
          │
          ▼
Execute SQL Analytics
          │
          ▼
Visualize using Streamlit
```

---

# 💻 Installation

Clone the repository

```bash
git clone https://github.com/nith1n17/spotify-insights-platform.git
```

Navigate into the project

```bash
cd spotify-insights-platform
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment

macOS/Linux

```bash
source .venv/bin/activate
```

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
SPOTIFY_CLIENT_ID=YOUR_CLIENT_ID
SPOTIFY_CLIENT_SECRET=YOUR_CLIENT_SECRET

MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=YOUR_PASSWORD
MYSQL_DATABASE=spotify_insights_db
```

Run the application

```bash
streamlit run src/app.py
```

---

# 📸 Dashboard Preview

## Home Dashboard

<img width="1470" height="956" alt="Screenshot 2026-07-17 at 12 41 11 AM" src="https://github.com/user-attachments/assets/7db72e72-d617-4af8-b2a1-d0864440caf5" />



---

## Track Duration Analysis

<img width="1470" height="956" alt="Screenshot 2026-07-17 at 12 41 21 AM" src="https://github.com/user-attachments/assets/6bba7aa2-fc80-4529-a88a-8af2b3006204" />


---

## Explicit vs Clean Tracks

<img width="1470" height="956" alt="Screenshot 2026-07-17 at 12 41 27 AM" src="https://github.com/user-attachments/assets/676a9dbe-1bcf-4a2d-af3a-7a64915a55c9" />


---

## Track List

<img width="1470" height="956" alt="Screenshot 2026-07-17 at 12 41 34 AM" src="https://github.com/user-attachments/assets/7761efbd-dbbd-4794-b2e4-a9a968ab8bcd" />


---

# 📚 Key Concepts Demonstrated

- REST API Integration
- ETL Pipeline
- Relational Database Design
- SQL Aggregation
- Data Processing
- Dashboard Development
- Interactive Visualization
- Environment Variable Management
- Layered Software Architecture

---

# 🚀 Future Improvements

Planned enhancements include:

- Database-first caching
- Artist-level analytics
- Album comparison
- Genre analytics
- Search history
- Recommendation engine
- Time-series visualizations
- Export analytics reports
- User authentication

---

# 👨‍💻 Author

**Nithin**

A portfolio project demonstrating practical skills in data engineering, API integration, SQL analytics, and dashboard development using Spotify album data.

---

## ⭐ If you found this project interesting, consider giving it a star!
