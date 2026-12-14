# Cloud Computing Project – Intelligent News Processing System

## Overview

This project is a cloud-based news processing system that collects news articles, automatically classifies them into categories using Natural Language Processing (NLP), stores the processed data in a database, and provides an interactive interface for retrieving and displaying articles by topic.

The system combines REST APIs, machine learning, Apache Kafka, SQL Server, Docker, and Gradio to create a modular and scalable news processing pipeline.

## Key Features

- **Automated News Collection:** Fetches news articles from The Guardian API.
- **AI-Powered Classification:** Uses Hugging Face models to classify news articles into predefined categories.
- **Database Integration:** Stores processed articles and their metadata in SQL Server.
- **Event-Driven Communication:** Uses Apache Kafka to exchange article identifiers between system components.
- **Interactive User Interface:** Provides a Gradio interface for browsing articles by category.
- **Article Retrieval:** Retrieves relevant articles from the database based on the selected category.
- **Containerized Infrastructure:** Uses Docker Compose to manage Kafka and ZooKeeper services.

## System Architecture

The system consists of several independent components that communicate through APIs, Kafka, and a shared database.

### 1. News Processing API – `app_server`

The News Processing API is responsible for collecting and processing news articles.

Main responsibilities:

- Fetches news articles from The Guardian API.
- Processes article content.
- Uses a Hugging Face classification model to determine the appropriate category.
- Stores article information and classification results in SQL Server.

### 2. API Gateway – `gateway`

The gateway component serves as an entry point for communication with the backend services.

It provides a centralized layer for routing requests to the relevant application components.

### 3. Kafka Consumer – `ui_server`

The Kafka consumer handles messages received from Kafka topics.

Main responsibilities:

- Connects to the Kafka broker.
- Subscribes to the relevant category topics.
- Receives messages containing article IDs.
- Retrieves the corresponding articles from SQL Server using `pyodbc`.
- Passes the retrieved information to the user interface.

Kafka messages use JSON format:

```json
{
    "article_id": 123
}
```

### 4. User Interface – `ui_server`

The interactive interface is implemented using Gradio.

Users can select one of the available news categories:

- Sports
- Politics
- Entertainment
- Technology
- Others

When a category is selected, the application retrieves the corresponding articles and displays them in an organized format.

The interface also supports displaying article-related images and Named Entity Recognition (NER) information where available.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Apache Kafka | Asynchronous message communication |
| ZooKeeper | Kafka coordination service |
| SQL Server | Relational database |
| pyodbc | Python connectivity to SQL Server |
| Hugging Face | NLP and text classification |
| The Guardian API | News article collection |
| Gradio | Interactive user interface |
| Docker | Containerization |
| Docker Compose | Infrastructure management |
| JSON | Message serialization |

## Database

The project uses Microsoft SQL Server to store news articles and their associated metadata.

The `Posts` table contains the following columns:

| Column | Description |
|---|---|
| `newId` | Unique article identifier |
| `comments` | Article comments or related information |
| `content` | Article content |
| `date` | Publication date |
| `topic` | Assigned news category |

The database is accessed from Python using the `pyodbc` library.

## Kafka Architecture

Apache Kafka is used for asynchronous communication between the news processing and user interface components.

### Topics

The application uses category-based Kafka topics:

- `sports`
- `politics`
- `entertainment`
- `technology`
- `others`

Each message contains the ID of an article stored in the database.

### Message Flow

1. An article is processed and assigned a category.
2. Its identifier is communicated through the corresponding Kafka topic.
3. The consumer listens to the relevant topic.
4. When a message arrives, the consumer extracts the article ID.
5. The consumer queries SQL Server to retrieve the full article.
6. The retrieved article is displayed in the Gradio interface.

### Kafka Configuration

The Kafka broker is configured to run locally at:

```text
localhost:9092
```

The ZooKeeper service is exposed on:

```text
localhost:22181
```

The application uses the `KAFKA_BROKER` configuration variable for the broker connection.

## Getting Started

### Prerequisites

Before running the project, make sure the following tools are installed:

- Python 3.10 or later (use the version specified by the project dependencies if different).
- Git.
- Docker Desktop.
- Docker Compose.
- Microsoft SQL Server.
- ODBC Driver for SQL Server.
- A Guardian API key.
- A Hugging Face account or access token if required by the selected model.

### 1. Clone the Repository

```bash
git clone https://github.com/tamarklein05/CloudComputingProject.git

cd CloudComputingProject
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

On macOS/Linux:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add the required configuration values according to the project's configuration modules.

Typical settings include:

```env
KAFKA_BROKER=localhost:9092

GUARDIAN_API_KEY=your_guardian_api_key

HUGGINGFACE_API_TOKEN=your_huggingface_token

DB_SERVER=your_sql_server
DB_NAME=your_database_name
DB_USER=your_username
DB_PASSWORD=your_password
```

**Important:** The variable names above are illustrative. Make sure they match the actual configuration used by the application before running it.

Never commit API keys, passwords, or other sensitive credentials to GitHub.

### 5. Start Kafka and ZooKeeper

The project uses Docker Compose to start the Kafka infrastructure.

Run:

```bash
docker compose up -d
```

Check that the containers are running:

```bash
docker compose ps
```

The expected services are:

- ZooKeeper – `confluentinc/cp-zookeeper:7.9.1`
- Kafka – `confluentinc/cp-kafka:7.9.1`

Kafka should be accessible at `localhost:9092`.

### 6. Create Kafka Topics

Create the required topics before starting the application.

Example:

```bash
docker compose exec kafka kafka-topics \
    --create \
    --topic sports \
    --bootstrap-server localhost:9092 \
    --partitions 1 \
    --replication-factor 1
```

Repeat the command for:

- `politics`
- `entertainment`
- `technology`
- `others`

To verify the available topics:

```bash
docker compose exec kafka kafka-topics \
    --list \
    --bootstrap-server localhost:9092
```

### 7. Start the Application

Run the application components using their respective entry points.

For example, from the project root:

```bash
python -m app_server.main
```

```bash
python -m gateway.main
```

Start the Gradio interface using its configured entry point.

If the UI is launched directly from `ui_server/views/app.py`, use:

```bash
python -m ui_server.views.app
```

Make sure each component is started in a separate terminal when they run as independent processes.

**Note:** The exact startup commands and execution order should follow the actual application entry points and configuration.

## Running the System

Once all services are running:

1. Make sure Docker containers are active.
2. Verify that Kafka is accessible.
3. Make sure SQL Server is running and the database is available.
4. Start the backend processing service.
5. Start the gateway.
6. Start the Kafka consumer and Gradio interface.
7. Open the Gradio interface in your browser.
8. Select a news category to retrieve and display articles.
