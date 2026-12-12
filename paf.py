import pandas as pd
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.max_colwidth', None)
pd.set_option('display.width', None)
df = pd.read_excel('FSI-2023-DOWNLOAD.xlsx')
data=pd.DataFrame(df)
he=data.head(40)
strings=he.to_string()