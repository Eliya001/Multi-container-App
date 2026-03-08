Multi-Container Python + MySQL Application (Docker Compose)

## Overview:
This project demonstrates how to run a multi container application using Docker Compose.
A Python web application communicates with a MySQL database running in seperate container.
This project shows that how multiple services can work together in a containerized environment.

## Technologies Used

- python 
- Flask
- Docker
- Docker compose
- MySQl

How to Run the Project

1. Clone the repository

git clone

2. Move into the project folder

cd multi-container-app

3. Build and start containers

docker compose up --build

4. Open the application

http://localhost:5000

Available Endpoints
/
returns a simple message from the python application

/db
Tests the connection between the python container and the MySQL database.
 
