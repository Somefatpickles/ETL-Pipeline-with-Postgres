# Project: Data Modeling with Postgres

## Intro
Sparkify, a music streaming service, is looking to begin analyzing data surrounding song streaming and user activity, gathered from a recently developed streaming application. In order to begin performing analysis, Sparkify needs to create a Postgres-based database, alongside functional and replicable ETL processes using Python to migrate their data from its current form in JSON into the newly created database.

## Project Objective
For the purposes of this project, we will use a series of Python files to create the aforementioned Postgres database with all necessary tables, columns, and constraints to hold the data housed within the JSON filesets provided.

## Data Modeling
We will adhere to a star schema for this project, with four dimension tables and one fact table.

### Dimension Tables
1. *users* - Information specific to each user of the Sparkify app
    - songplay_id, start_time, user_id, level, song_id, artist_id, session_id, location, user_agent
2. *songs* - Information specific to each song contained within Sparkify's music repository
    - song_id, title, artist_id, year, duration
3. *artists* - Information specific to each artist
    - artist_id, name, location, latitude, longitude
4. *time* - Time-based information specific to when each unit of music streaming occurred
    - start_time, hour, day, week, month, year, weekday
    
### Fact Table
1. *songplays* - Records containing information specific to each unit of streaming
    - songplay_id, start_time, user_id, level, song_id, artist_id, session_id, location, user_agent
    
## Project Files
The functionality of the ETL processes developed is housed within the following three files:
1. *create_tables.py* - This file contains the requisite code which creates and connects to the Sparkify database (sparkifydb), drops tables, creates tables, etc.
2. *sql_queries.py* - This file contains the PostgreSQL queries used for querying sparkifydb (dropping/creating tables, inserting records, etc.)
3. *etl.py* - This file contains the functions used to perform the ETL processes and migrate the data housed within the JSON files into the Sparkify database.

## Running The Program
- **Step 1:** Run *create_tables.py* first. This ensures the Sparkify database and all needed tables and columns are created.
- **Step 2:** Run *etl.py* next. This will programmatically read the data from the JSON files and load the data into the Sparkify database.