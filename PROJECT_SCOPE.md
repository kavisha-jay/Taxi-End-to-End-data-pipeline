# NYC Taxi End-to-End Data Engineering Pipeline

## Problem Statement

The goal of this project is to build an end-to-end batch data pipeline that processes NYC Taxi trip data.

The pipeline will:

1. Extract taxi trip data from public NYC Taxi datasets
2. Store raw data in a data lake
3. Transform and clean the data
4. Load structured data into a data warehouse
5. Orchestrate the workflow using Apache Airflow
6. Visualize insights using a BI dashboard

This project simulates a real-world modern data engineering architecture.

## Architecture

The pipeline architecture is designed using a modern data stack.

Source: NYC Taxi Parquet Dataset

Ingestion: Python scripts

Data Lake: MinIO (S3-compatible storage)

Transformation: PySpark

Data Warehouse: PostgreSQL

Orchestration: Apache Airflow

Dashboard: Metabase

Environment: Docker Compose

## Data Flow

The pipeline processes data in the following sequence:

1. Python downloads NYC Taxi dataset files
2. Raw files are uploaded to MinIO (data lake)
3. PySpark reads raw data from MinIO
4. PySpark cleans and transforms the dataset
5. Transformed data is loaded into PostgreSQL
6. Airflow orchestrates the pipeline tasks
7. Metabase connects to PostgreSQL to visualize insights

## Final Warehouse Tables

### fact_trips

This is the main table containing trip-level information.

Columns:

- trip_id
- pickup_datetime
- dropoff_datetime
- pickup_location_id
- dropoff_location_id
- passenger_count
- trip_distance
- fare_amount
- total_amount
- payment_type
- trip_duration_minutes

### dim_pickup_location

This table contains information about pickup locations.

Columns:

- location_id
- zone
- borough
- service_zone

### dim_dropoff_location

This table contains information about dropoff locations.

Columns:

- location_id
- zone
- borough
- service_zone

### dim_date

This table stores date related information for analytics.

Columns:

- date_key
- full_date
- day
- month
- year
- weekday
- weekend_flag

## Optional Tables (Future Improvements)

### trip_summary_daily

Daily summary of taxi trips.

Metrics:
- total trips
- average fare
- average trip distance

### trip_summary_zone

Zone level trip statistics.

Metrics:
- trips per zone
- average fare per zone


## Analytics Questions

The dashboard will provide insights about taxi trip patterns in New York City.

The pipeline should support answering the following questions:

1. How many taxi trips happen per day?
2. What are the busiest pickup zones?
3. What are the busiest dropoff zones?
4. What is the average fare amount by day?
5. What is the average trip distance?
6. What time of day has the highest demand for taxis?
7. What payment types are most commonly used?


## Required Source Columns

To answer the analytics questions, the following columns from the NYC Taxi dataset are required:

- tpep_pickup_datetime
- tpep_dropoff_datetime
- PULocationID
- DOLocationID
- passenger_count
- trip_distance
- fare_amount
- total_amount
- payment_type


## Derived Columns

During the transformation step, additional columns will be created from the raw dataset.

These include:

- pickup_date
- pickup_hour
- trip_duration_minutes
- pickup_date_key

pickup_date  
Derived from tpep_pickup_datetime. Used for daily trip analysis.

pickup_hour  
Extracted from pickup datetime to analyze trip demand by hour.

trip_duration_minutes  
Calculated using pickup and dropoff timestamps.

pickup_date_key  
Used as a foreign key to connect with the dim_date table.


## Planned Dashboard Visualizations

The Metabase dashboard will contain the following charts:

1. Trips per Day  
   Line chart showing number of taxi trips per day.

2. Busiest Pickup Zones  
   Bar chart showing zones with the highest number of pickups.

3. Busiest Dropoff Zones  
   Bar chart showing zones with the highest number of dropoffs.

4. Average Fare by Day  
   Line chart showing how the average fare changes daily.

5. Average Trip Distance  
   KPI or summary metric showing average distance.

6. Trips by Hour of Day  
   Bar chart showing demand for taxis by hour.

7. Payment Type Distribution  
   Pie chart showing the distribution of payment types.