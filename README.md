# MRO Selection API

## Overview

The MRO Selection API provides a REST interface for selecting Maintenance, Repair and Overhaul (MRO) alternatives based on user preferences and predefined selection criteria.

The API integrates external data sources with an internal **Analytic Hierarchy Process (AHP)** decision-making engine to evaluate alternatives and identify suitable MRO options.

The AHP engine is an internal service dependency and is not part of the public API interface.

## Installation

### Prerequisites

- Python 3.12 or later
- Docker and Docker Compose (for containerized deployment)

### Option 1: Local installation

Clone the repository:

```bash
git clone https://github.com/UniMaaS-project-eu/mro_selection_ahp.git
cd mro_selection_ahp/API
```

Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the required environment variables:

```bash
export DATA_URL=http://localhost:8132/
export AHP_URL=http://localhost:8888/
```

Start the API:

```bash
uvicorn api:app --host 0.0.0.0 --port 8000
```

The API will be available at:

`http://localhost:8000`

### Option 2: Docker deployment

The API can also be deployed using Docker Compose.

Create the shared Docker network (if it does not already exist):

```bash
docker network create mro-sel-net
```

Navigate to the API directory and start the service:

```bash
cd API
docker compose up --build -d
```

The API will be accessible at:

`http://localhost:8002`

The deployment expects the internal AHP service to be accessible through the shared Docker network.

## API Documentation

The API provides the following REST endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks API availability. |
| GET | `/data` | Retrieves available MRO alternatives. |
| GET | `/select_mro` | Performs MRO selection using default preferences. |
| POST | `/order/custom` | Performs selection using numerical preference weights. |
| POST | `/order/simple` | Provides selection using predefined preference profiles. |
| POST | `/ahp/simple` | Executes the selection process and returns detailed results. |

### Custom selection

The `/order/custom` endpoint accepts a JSON request containing user-defined preference weights.

Example request:

```json
{
  "preferences": [0.35, 0.15, 0.35, 0.15]
}
```

The preference vector represents the relative importance assigned to the decision criteria.

For local deployment, replace port `8002` with `8000`.

These services must be accessible to the API for the complete selection workflow to operate.

## License

This project is distributed under the Apache License 2.0. See the [LICENSE](LICENSE) file for details.
