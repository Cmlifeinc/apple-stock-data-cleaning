This project focuses specifically on dataset validation and structural cleaning prior to modeling.

## Apple Stock & Fundamentals Data Cleaning

### Objective
Clean and prepare an enriched Apple stock dataset for modeling.

### Steps Performed
- Verified dataset structure (shape, columns, dtypes)
- Converted `date` from object to datetime
- Diagnosed structural missingness in revenue fields
- Identified regime shift (fundamentals begin 2017-10-02)
- Removed pre-fundamental rows
- Removed incomplete trailing quarter rows
- Validated no remaining null values
- Confirmed realistic financial magnitudes

### Final Dataset
- Rows: 2010
- Columns: 81
- Date Range: 2017-10-02 to 2025-09-30
- No missing values
- Model-ready

### Files Included
- `aapl_master_cleaned_SAMPLE_200rows.csv` (sample for preview)

### Data Decisions

- Identified where fundamentals begin in the dataset (2017-10-02)
- Removed rows without consistent revenue data
- Ensured no remaining missing values
- Validated basic statistical ranges for accuracy

The resulting dataset is clean and consistent for analysis or modeling.
