import pandas as pd
from io import StringIO

def save(answer):
    df = pd.read_csv(StringIO(answer))
    print(df.to_string(index=False))
    use=input('enter the file name')
    df.to_excel(use+".xlsx", index=False)