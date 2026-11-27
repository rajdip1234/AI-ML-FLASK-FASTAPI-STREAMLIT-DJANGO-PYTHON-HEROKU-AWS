def profile_dataframe(df):
    return {
        "rows": int(len(df)),
        "columns": int(len(df.columns)),
        "duplicate_ids": int(df["id"].duplicated().sum()) if "id" in df else None,
        "missing_by_column": df.isna().sum().sort_values(ascending=False).to_dict(),
        "dtypes": {k: str(v) for k, v in df.dtypes.items()},
        "numeric_summary": df.select_dtypes("number").describe().round(2).to_dict(),
    }
