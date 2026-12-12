cat > README.md <<'EOF'
# Music Library System

A Python `Song` class that models songs and tracks library-wide statistics.

## Features
- Create songs with a `name`, `artist`, and `genre`
- `count`: total number of songs
- `genres` / `artists`: unique lists
- `genre_count` / `artist_count`: songs per genre and per artist

## Usage
    from lib.song import Song
    Song("99 Problems", "Jay-Z", "Rap")
    print(Song.count)  # 1

## Run tests
    pytest -v
EOF