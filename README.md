# Movie Database Manager

A Python-based movie database application that allows you to manage your movie collection with data fetched from the OMDb API. The application stores movie information in a local SQLite database and provides a command-line interface for various operations.

## Features

- **Add Movies**: Search and add movies from OMDb API with automatic data retrieval (title, year, rating, poster)
- **List Movies**: View all movies in your collection
- **Delete Movies**: Remove movies from your database
- **Update Movies**: Modify movie ratings and years
- **Statistics**: View average rating, median rating, best and worst movies
- **Random Movie**: Get a random movie suggestion from your collection
- **Search**: Find movies by partial title match
- **Sort by Rating**: Display movies ordered by their ratings

## Prerequisites

- Python 3.7+
- OMDb API key (get one free at [omdbapi.com](http://www.omdbapi.com/apikey.aspx))

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Movie-Project
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root directory:
```bash
echo "API_KEY=your_omdb_api_key_here" > .env
```

Replace `your_omdb_api_key_here` with your actual OMDb API key.

## Usage

Run the application:
```bash
python movies_processor.py
```

### Menu Options

```
0. Exit
1. List movies
2. Add movie
3. Delete movie
4. Update movie
5. Stats
6. Random movie
7. Search movie
8. Movies sorted by rating
```

## Project Structure

```
Movie-Project/
├── movies_processor.py      # Main application with CLI interface
├── movie_storage_sql.py     # Database operations and API integration
├── movies.sqlite3           # SQLite database (created automatically)
├── .env                     # API key configuration (not in version control)
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Database Schema

The application uses SQLite with the following table structure:

```sql
CREATE TABLE movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT UNIQUE NOT NULL,
    year INTEGER NOT NULL,
    rating REAL NOT NULL
)
```

## API Integration

The application integrates with the OMDb API to fetch movie data including:
- Title
- Year
- IMDb Rating
- Poster URL
- Additional metadata

## Dependencies

- **SQLAlchemy**: Database ORM for SQLite operations
- **requests**: HTTP library for API calls
- **python-dotenv**: Environment variable management

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is open source and available under the MIT License.
