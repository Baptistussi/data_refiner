# Data Refiner

This data refinement pipeline calculates the sum of all valid entry values from quarterly session data across three departments (MDR, SA, WB) for Q4 2025.

## Methodology

The solution is organized as a simple pipeline with three stages: reading, validation, and aggregation.

### 1. **Reading**
#### File Discovery:
The main script walks through the data folder and discovers files in three formats (CSV, MDR, TXT)

#### Format-Specific Readers:
Each file format has a dedicated reader that normalizes raw data into a common dictionary structure with fields: department, processor, bin, category, value, timestamp

### 2. **Validation**
#### Validation via Pydantic Model:
The `ArturicRecord` model enforces strict validation rules:
   - Department must be one of: MDR, SA, WB
   - Processor must be one of: James.L, Nora.K, Arthur.B, Lena.P, Felix.G, Dr.Voss, Clara.M
   - Bin must be: GR, BL, AX, or SP
   - Category must be: alpha, beta, gamma, delta
   - Value must be > 0
   - Timestamp must fall within Q4 2025 (Oct 1 - Dec 31, 2025)

#### Error Logging:
Invalid records are logged to `errors.jsonl` with field-level detail

### 3. **Aggregation**:
Valid records are summed and persisted to `aggregate.json`

## Anomalies Found

The pipeline identified **168 invalid records** across several categories:

| Error Type | Count | Description |
|-----------|-------|-----------|
| Invalid department | 95 | Values like HR, QA, TESTING (not MDR/SA/WB) |
| Out-of-range timestamp (after Q4) | 62 | Dates in Jan 2026 |
| Out-of-range timestamp (before Q4) | 9 | Dates in Aug/Sep 2025 |
| Invalid processor | 13 | Webb.T (not in allowed list) |
| Zero value | 1 | Value equals 0 |

The most significant data quality issues were:
- **MDR-0165, 0169, 0172-0174, 0177**: Contained records from non-existent departments (HR, QA, TESTING)
- **MDR-0180, 0181, 0183**: Had dates in January 2026 (outside Q4)
- **MDR-0190**: Referenced unknown processor "Webb.T"

## Usage

### Setup
```bash
# Install dependencies with uv
uv sync
```

### Prerequisites
Extract the quarterly data archive:
```bash
cd data/
tar -xf ../quarterly_output.tar.gz
```

Or to process a different dataset:
```bash
cp /path/to/other/quarterly_output.tar.gz ./data/
cd data/
tar -xf quarterly_output.tar.gz
```

### Running the Pipeline
```bash
python main.py ./data/sessions
```

### Cleaning Results
To clear all output files and start fresh:
```bash
./clean_progress.sh
```

This removes:
- `aggregate.json` - the summed valid values
- `errors.jsonl` - validation error log
- `progress.json` - processing state

## Findings

**Total Sum of Valid Entries: 1,350,141.67**

This represents the aggregate value of all valid records across MDR, SA, and WB departments for Q4 2025.