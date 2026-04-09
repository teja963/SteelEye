# Data Engineer Technical Assessment

## Overview
This project processes large XML files from ESMA and converts them into a structured CSV format.

## Key Features
- Stream-based XML parsing using `iterparse`
- Handles large files (500MB+)
- Modular OOP architecture
- Pandas-based transformation
- Data validation to remove invalid records
- Cloud-agnostic storage using `fsspec`
- Unit and integration testing with pytest

## Architecture
- parser → Extract data from XML
- transformer → Apply transformations
- storage → Save and upload
- pipeline → Orchestrates entire flow

## Design Decisions
- Used streaming parser to avoid memory overload
- Chunk processing to handle large datasets
- Filtered invalid rows to maintain data quality
- Modular design for maintainability

## How to Run

```bash
pip install -r requirements.txt
python3 main.py

## Testing the results
pytest -v