import pandas as pd

# CSV file load karo
df = pd.read_csv("restaurants.csv")

# Sirf un rows ko rakho jahan website missing hai
cleaned_df = df[
    df["Website"].isna() | 
    (df["Website"].astype(str).str.strip() == "")
]

# New cleaned file save karo
cleaned_df.to_csv("restaurants_no_website.csv", index=False)

print("Done! Cleaned file saved.")