# OpenAPI Endpoint Extractor

A simple Python script to extract all API endpoints (HTTP methods and paths) from an OpenAPI/Swagger specification (`openapi.json`).

## Features

- Reads an OpenAPI JSON specification.
- Extracts all available API endpoints.
- Displays the HTTP method and endpoint path.
- Works with OpenAPI 3.x and Swagger JSON files.

## Requirements

- Python 3.7+

No external libraries are required.

## Project Structure

```
.
├── openapi.json
├── api_extract_endpoint.py
└── README.md
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/openapi-endpoint-extractor.git
```

### 2. Navigate to the Project Directory

```bash
cd openapi-endpoint-extractor
```
### 3. Place Your OpenAPI Specification

Copy your OpenAPI/Swagger specification file into the project directory and rename it to:

```text
openapi.json
```
## Usage

Place your `openapi.json` file in the same directory as the script.

Run:

```bash
python api_extract_endpoint.py
```

## Example Output

```text
GET /vendors
GET /vendors/{vendorId}
GET /vendors/{vendorId}/items
GET /vendors/{vendorId}/tags
GET /contracts
GET /users
GET /tags
```

## How It Works

The script:

1. Opens the `openapi.json` file.
2. Reads the OpenAPI specification.
3. Iterates through the `paths` section.
4. Prints each HTTP method with its corresponding endpoint.

Example:

```json
{
  "paths": {
    "/vendors": {
      "get": {}
    },
    "/users": {
      "post": {}
    }
  }
}
```

Output:

```text
GET /vendors
POST /users
```

## Use Cases

- API documentation
- Endpoint inventory
- Security testing
- API discovery
- Automation scripts

## License

MIT License
