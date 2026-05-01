import os
import glob
import psycopg2
import pandas as pd
from sql_queries import *


def process_song_file(cur, filepath):
    """
    Open JSON song files using sparkify database cursor and specified file path. Insert records into sparkifydb tables: songs and artists.
    
    Parameters:
        cur: Sparkify database cursor
        filepath: File path containing JSON song files
        
    Returns:
        none
    """
    # open song file
    df = pd.read_json(filepath, typ='series')
    df = df.to_frame().T

    # insert song record
    song_data = df[['song_id', 'title', 'artist_id', 'year', 'duration']].values
    song_data = song_data.tolist()[0]
    cur.execute(song_table_insert, song_data)
    
    # insert artist record
    artist_data = df[['artist_id', 'artist_name', 'artist_location', 'artist_latitude', 'artist_longitude']].values
    artist_data = artist_data.tolist()[0]
    cur.execute(artist_table_insert, artist_data)


def process_log_file(cur, filepath):
    """
    Open JSON log files using sparkify database cursor and specified file path. Insert records into sparkifydb tables: time, users, and songplays.
    
    Parameters:
        cur: Sparkify database cursor
        filepath: File path containing JSON log files
        
    Returns:
        none
    """
    # open log file
    df = pd.read_json(filepath, lines=True)

    # filter by NextSong action
    df = df[(df['page'] == 'NextSong')]

    # convert timestamp column to datetime
    t = pd.to_datetime(df['ts'], unit='ms', errors='coerce')
    
    # insert time data records
    time_df = pd.DataFrame({
    'timestamp': t,
    'hour': t.dt.hour,
    'day': t.dt.day,
    'week_of_year': t.dt.week,
    'month': t.dt.month,
    'year': t.dt.year,
    'weekday': t.dt.day_name()
    })

    for i, row in time_df.iterrows():
        cur.execute(time_table_insert, list(row))

    # load user table
    user_df = df[['userId', 'firstName', 'lastName', 'gender', 'level']]

    # insert user records
    for i, row in user_df.iterrows():
        cur.execute(user_table_insert, row)

    # Replace ts column data in original dataframe with converted datetime data
    df['ts'] = t
    
    # insert songplay records
    for index, row in df.iterrows():
        
        # get songid and artistid from song and artist tables
        cur.execute(song_select, (row.song, row.artist, row.length))
        results = cur.fetchone()
        
        if results:
            songid, artistid = results
        else:
            songid, artistid = None, None

        # insert songplay record
        songplay_data = (row.ts, row.userId, row.level, songid, artistid, row.sessionId, row.location, row.userAgent)
        cur.execute(songplay_table_insert, songplay_data)


def process_data(cur, conn, filepath, func):
    """
    Obtain all files matching a .json extension from the specified filepath. Iterate over each file found and process data using the given function with the Sparkify database cursor and connection.
    
    Parameters:
        cur: Sparkify database cursor
        conn: Sparkify connection object
        filepath: File path containing JSON song or log files
        func: The function used to process JSON song or log file data (process_song_file or process_log_file)
        
    Returns:
        none
    """
    
    # get all files matching extension from directory
    all_files = []
    for root, dirs, files in os.walk(filepath):
        files = glob.glob(os.path.join(root,'*.json'))
        for f in files :
            all_files.append(os.path.abspath(f))

    # get total number of files found
    num_files = len(all_files)
    print('{} files found in {}'.format(num_files, filepath))

    # iterate over files and process
    for i, datafile in enumerate(all_files, 1):
        func(cur, datafile)
        conn.commit()
        print('{}/{} files processed.'.format(i, num_files))


def main():
    conn = psycopg2.connect("host=127.0.0.1 dbname=sparkifydb user=student password=student")
    cur = conn.cursor()

    process_data(cur, conn, filepath='data/song_data', func=process_song_file)
    process_data(cur, conn, filepath='data/log_data', func=process_log_file)

    conn.close()


if __name__ == "__main__":
    main()