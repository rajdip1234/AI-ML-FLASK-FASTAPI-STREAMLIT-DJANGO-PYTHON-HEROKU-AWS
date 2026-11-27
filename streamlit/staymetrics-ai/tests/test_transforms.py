import pandas as pd
import pytest
from staymetrics.transforms import clean_listings, parse_price, add_outlier_flags

def sample():
    return pd.DataFrame({
        "id":[1,2,2,3], "name":["A","B","B duplicate","C"],
        "neighbourhood_cleansed":["X","Y","Y","X"],
        "latitude":[40.7,40.8,40.8,40.7], "longitude":[-73.9,-73.8,-73.8,-73.9],
        "room_type":["Entire home/apt","Private room","Private room","Shared room"],
        "price":["$100.00","$80","$80","$0"], "minimum_nights":[1,2,2,1],
        "number_of_reviews":[10,5,5,0], "availability_365":[100,200,200,365]
    })

def test_price_parser():
    assert parse_price("$1,250.50") == 1250.50
    assert pd.isna(parse_price("not available"))

def test_cleaning_deduplicates_and_rejects_zero_price():
    result = clean_listings(sample())
    assert result.id.tolist() == [1,2]
    assert result.price.tolist() == [100.0,80.0]

def test_missing_columns_raise():
    with pytest.raises(ValueError):
        clean_listings(pd.DataFrame({"id":[1]}))

def test_outlier_flag_type():
    result = add_outlier_flags(clean_listings(sample()))
    assert result.price_outlier.dtype == bool
