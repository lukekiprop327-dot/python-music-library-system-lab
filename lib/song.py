class Song:
    # Class attributes: shared by every Song instance
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artist_count = {}
    artists_count = artist_count  # alias: supports both spellings

    def __init__(self, name, artist, genre):
        # Instance attributes
        self.name = name
        self.artist = artist
        self.genre = genre

        # Class methods trigger whenever a new song is created
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artist_count(artist)

    @classmethod
    def add_song_to_count(cls):
        """Increment the total song count by one."""
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        """Add a genre only if it is not already listed."""
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        """Add an artist only if they are not already listed."""
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        """Increment a genre's count, or start it at 1 if it is new."""
        if genre in cls.genre_count:
            cls.genre_count[genre] += 1
        else:
            cls.genre_count[genre] = 1

    @classmethod
    def add_to_artist_count(cls, artist):
        """Increment an artist's count, or start it at 1 if they are new.

        artist_count and artists_count are normally the same dict. If a test
        replaces one of them, we still update both, but never twice for the
        same dict.
        """
        targets = {id(cls.artist_count): cls.artist_count,
                   id(cls.artists_count): cls.artists_count}
        for counts in targets.values():
            if artist in counts:
                counts[artist] += 1
            else:
                counts[artist] = 1

    @classmethod
    def add_to_artists_count(cls, artist):
        """Plural-named version required by the lab instructions."""
        cls.add_to_artist_count(artist)