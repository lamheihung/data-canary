import polars as pl
from typing import Any, Dict


def analyze_column(col: str, lf: pl.LazyFrame, row_count: int, top_n: int = 5) -> Dict[str, Any]:
    """
    Analyzes a single column using LazyFrame operations for memory efficiency.

    Args:
        col: The name of the column to analyze.
        lf: The Polars LazyFrame containing the data.
        row_count: Total number of rows in the dataset.
        top_n: Number of top values to sample.

    Returns:
        A dictionary containing the column's profile statistics.
    """
    column_expr = pl.col(col)

    # Use collect_schema() to avoid performance warnings
    schema = lf.collect_schema()
    dtype_str = str(schema[col])

    # Build aggregations for this column
    aggs = [
        column_expr.null_count().alias("null_count"),
        column_expr.n_unique().alias("distinct_count"),
    ]

    # Add numeric aggregations if needed
    is_numeric = schema[col].is_numeric()
    if is_numeric:
        aggs.extend(
            [
                column_expr.min().alias("min"),
                column_expr.max().alias("max"),
            ]
        )

    # Execute aggregations
    agg_results = lf.select(aggs).collect(engine="streaming")

    null_count = agg_results["null_count"][0]
    distinct_count = agg_results["distinct_count"][0]
    null_ratio = float(null_count / row_count) if row_count > 0 else 0.0
    distinct_ratio = float(distinct_count / row_count) if row_count > 0 else 0.0

    # Get top values using head() instead of value_counts
    # This is more memory-friendly for large datasets
    top_values_list = []
    if distinct_count > 0 and row_count > 0:
        # For top values, we use sample + head approach
        if distinct_count <= top_n * 10:  # If relatively small cardinality
            # Use value_counts for accuracy
            value_counts = (
                lf.select(column_expr)
                .collect(engine="streaming")
                .get_column(col)
                .value_counts()
                .head(top_n)
                .to_dicts()
            )
            top_values_list = [f"{item[col]} ({item['count']})" for item in value_counts]
        else:
            # For high cardinality, just sample distinct values
            sample_values = (
                lf.select(column_expr)
                .unique()
                .head(top_n)
                .collect(engine="streaming")
                .get_column(col)
                .to_list()
            )
            top_values_list = [str(val) for val in sample_values]

    col_info = {
        "name": col,
        "dtype": dtype_str,
        "null_count": null_count,
        "null_ratio": null_ratio,
        "distinct_count": distinct_count,
        "distinct_ratio": distinct_ratio,
        "top_values_sample": top_values_list,
    }

    if is_numeric and null_count < row_count:
        col_info["min"] = agg_results["min"][0]
        col_info["max"] = agg_results["max"][0]
    elif is_numeric:
        col_info["min"] = None
        col_info["max"] = None

    return col_info


def run_basic_checks(lf: pl.LazyFrame) -> Dict[str, Any]:
    """
    Runs basic data profiling checks (row count, duplicates, null ratios) using Polars Lazy API.

    Args:
        lf: The input Polars LazyFrame.

    Returns:
        A dictionary containing the full data profile and a list of issues found.
    """
    # Get row count and basic info first (single collect)
    basic_info = lf.select(pl.count()).collect(engine="streaming")
    row_count = basic_info["count"][0]

    # Get schema using collect_schema() to avoid performance warnings
    schema_dict = lf.collect_schema()
    schema = {col: str(dtype) for col, dtype in schema_dict.items()}

    # Calculate stats for all columns using LazyFrame operations
    columns = [analyze_column(col, lf, row_count) for col in schema_dict.names()]

    issues = list()

    # Check for duplicates using LazyFrame operations (more memory-efficient)
    # We use the fact that a filtered count is cheaper than finding all duplicates
    if row_count > 0:
        # Method: Count how many rows have duplicates by using a window function
        # This is more complex but avoids collecting the full DataFrame
        # For now, we'll use a simpler approach: count unique rows vs total rows

        # Count total rows and unique rows
        unique_lf = lf.unique().select(pl.count())
        unique_result = unique_lf.collect(engine="streaming")
        unique_rows = unique_result["count"][0]

        duplicate_rows = row_count - unique_rows

        if duplicate_rows > 0:
            issues.append(
                {
                    "severity": "warning",
                    "type": "duplicate_rows",
                    "message": f"There are {duplicate_rows} duplicate rows.",
                }
            )
    else:
        duplicate_rows = 0

    # Basic warning: High null ratio (over 30%)
    for col_info in columns:
        col = col_info["name"]
        null_ratio = col_info["null_ratio"]

        if null_ratio > 0.3:
            issues.append(
                {
                    "severity": "warning",
                    "type": "high_null_ratio",
                    "column": col,
                    "message": f"Column '{col}' has {null_ratio:.0%} missing values.",
                }
            )

    profile: Dict[str, Any] = {
        "row_count": row_count,
        "duplicate_rows": duplicate_rows,
        "schema": schema,
        "columns": columns,
        "issues": issues,
    }

    return profile
