import pandas as pd

data = {
    "Customer_ID": ["C001", "C002", "C003", "C004", "C005"],
    "Customer_Name": [
        "  Alice Johnson ",
        "BOB smith",
        "charlie  Brown",
        "Daisy-Miller",
        "  Evan O'Connor "
    ],
    "Email": [
        "Alice.Johnson@GMAIL.com",
        "bob_smith@yahoo.COM",
        "CHARLIE.brown@outlook.com",
        "daisy-miller@Gmail.Com",
        "evan.oconnor@icloud.COM"
    ],
    "City": [
        " New York ",
        "london",
        "  SAN FRANCISCO",
        "Berlin ",
        " mumbai"
    ],
    "Product": [
        " Smart Phone ",
        "Laptop",
        " wireless Headphones ",
        "Tablet",
        " smart Watch "
    ]
}

df = pd.DataFrame(data)

print(df["Customer_Name"].str.lower())
print(df["Email"].str.split("@").str[0])
print(df["Product"].str.contains("phone", case=False))

print(
    df["Product"]
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)
