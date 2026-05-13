# MediCare+ Messaging Service

Standalone microservice for patient messaging. Extracted from the MediCare+ monolith.


## Quick Start

```bash
# Build
docker build -t medicare-messaging:basic -f docker/Dockerfile .

# Run
docker run -p 8080:8080 -e DB_HOST=localhost -e DB_USER=medicare medicare-messaging:basic
```

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| DB_HOST | localhost | Database hostname |
| DB_PORT | 3306 | Database port |
| DB_USER | medicare | Database username |
| DB_PASS | medicare123 | Database password |
| DB_NAME | medicare_db | Database name |
| PORT | 8080 | Application port |
| LOG_LEVEL | INFO | Logging level |

## API Endpoints

- `GET /health` - Health check
- `GET /live` - Liveness probe
- `GET /ready` - Readiness probe
- `GET /messages` - HTML message list
- `GET /api/messages` - REST API list
- `POST /api/messages` - Create message
- `GET /api/messages/<id>` - Get message
- `PUT /api/messages/<id>` - Update message
- `DELETE /api/messages/<id>` - Delete message


# test ci
