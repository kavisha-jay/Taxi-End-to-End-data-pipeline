3. Why each service is here

postgres
This is your warehouse. Final cleaned tables like fact_trips and dimensions will go here.

minio
This is your data lake. Raw parquet files will be stored here first. MinIO exposes an API port and a separate console/UI port; the console can be configured with --console-address.

airflow-init
This runs one time to initialize the Airflow metadata database and create the admin user. Airflow’s official Docker docs use an initialization step before the webserver/scheduler start.

airflow-webserver
This gives you the Airflow UI in the browser.

airflow-scheduler
This actually triggers and schedules DAG runs.

metabase
This is your BI/dashboard layer. Metabase officially supports Docker deployment through its official image.

4. Start the containers

From the project root, run:

docker compose up -d

Then check status:

docker compose ps
5. Open each service in the browser

After the containers are up, open:

Airflow
http://localhost:8080

MinIO console
http://localhost:9001

Metabase
http://localhost:3000

PostgreSQL is not opened in a browser; you connect to it with DBeaver or pgAdmin using:

Host: localhost

Port: 5432

Database: taxi_dw

Username: taxi_user

Password: taxi_pass

The official Postgres image supports setup through POSTGRES_PASSWORD, with POSTGRES_USER and POSTGRES_DB used to define the superuser and default database.

6. What success looks like

You have completed this step correctly when:

docker compose ps shows all services running

Airflow UI opens

MinIO console opens

Metabase setup page opens

DBeaver can connect to PostgreSQL

7. What not to do yet

Do not add Spark to Docker yet.

Your original plan is right: get these core services working first, then build the ingestion script, then storage upload, then warehouse loading. After the basic pipeline works, add Spark as the transformation runtime.

So your current order should be:

Docker infra up

test PostgreSQL connection

test MinIO access

write download_taxi_data.py

write upload_to_minio.py

only then add transformation execution

8. One important beginner note

For this project, Airflow should orchestrate scripts that already work manually.

That means before you create DAGs, these should work from terminal:

python app/ingestion/download_taxi_data.py
python app/storage/upload_to_minio.py
python app/warehouse/load_to_postgres.py

Airflow comes after manual scripts are proven.

9. Your task for this step

Do these exactly:

create the extra folders

write .env

write docker-compose.yml

run docker compose up -d

check UIs

confirm PostgreSQL connection in DBeaver

After that, Step 6 is done.

Next I can give you the exact code for a small download_taxi_data.py script so you can move into Step 7.