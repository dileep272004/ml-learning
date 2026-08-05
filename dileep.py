from sklearn.impute import SimpleImputer

def clean_dataset(df):
    num_cols = df.select_dtypes(include=["int64", "float64"]).columns
    cat_cols = df.select_dtypes(include=["object", "category", "bool"]).columns

    num_imputer = SimpleImputer(strategy="mean")
    df[num_cols] = num_imputer.fit_transform(df[num_cols])

    cat_imputer = SimpleImputer(strategy="most_frequent")
    df[cat_cols] = cat_imputer.fit_transform(df[cat_cols])

    return df

def my_pow(base, exponent):
    if base == 0 and exponent == 0:
        return 0
    return base ** exponent