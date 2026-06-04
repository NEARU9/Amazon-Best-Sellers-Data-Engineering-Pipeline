import pandas as pd

def extract():
    df = pd.read_csv("data/Amazon_bestsellers_items_2025.csv")
    return df

def transform(df):
    df = df.drop(columns=["Unnamed: 0"])

    df["product_star_rating"] = (
        df["product_star_rating"]
        .fillna(df["product_star_rating"].median())
    )

    df["product_num_ratings"] = (
        df["product_num_ratings"]
        .fillna(0)
    )

    return df

def load(df):
    df.to_csv(
        "data/processed/amazon_bestsellers_clean.csv",
        index=False
    )

def main():
    df = extract()
    df = transform(df)
    load(df)

if __name__ == "__main__":
    main()