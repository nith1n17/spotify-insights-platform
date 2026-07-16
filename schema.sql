CREATE DATABASE IF NOT EXISTS spotify_insights_db;

USE spotify_insights_db;

CREATE TABLE IF NOT EXISTS albums (

    album_id VARCHAR(50) PRIMARY KEY,

    album_name VARCHAR(255) NOT NULL,

    artist_name VARCHAR(255),

    release_date DATE,

    release_year INT,

    album_type VARCHAR(50),

    label_name VARCHAR(255),

    total_tracks INT,

    spotify_url TEXT,

    album_cover TEXT

);

CREATE TABLE IF NOT EXISTS tracks (

    track_id VARCHAR(50) PRIMARY KEY,

    album_id VARCHAR(50),

    track_name VARCHAR(255),

    track_number INT,

    duration_minutes DECIMAL(5,2),

    explicit BOOLEAN,

    FOREIGN KEY (album_id)
        REFERENCES albums(album_id)
        ON DELETE CASCADE

);