# import pandas as pd
# import numpy as np

# np.arange(0,20).reshape(5,4)    
# Create DataFrame
# df=pd.DataFrame(data=np.arange(0,20).reshape(5,4),index=["Row1","Row2","Row3","Row4","Row5"],columns=["column1","column2","column3","column4"])

# df.describe()

# print(df)


#indexing
# columnname , row index[Loc] ,rowindex columnindex number[.iloc]

# by using column name

# for_one_column=df["column1"]            its data type id series

# print(for_one_column)

# for_multiple_column=df[["column1","column2","column3"]]            its data type is dataframe

# print(for_multiple_column)

# by using rowindex[Loc]

# for_one_row=df.loc['Row2']                      its data type id series

# print(for_one_row)

# for_multiple_row=df.loc[['Row2','Row3']]                     its data type is dataframe

# print(for_multiple_row)


# by using rowindex columnindex number[.iloc]


# columnindex_number=df.iloc[2:4,1:3]

# print(columnindex_number)

# Assignment
# columnindex_number=df.iloc[:,[0,3]]

# print(columnindex_number)

# convert dataframe into arrays   (.values)
# df.iloc[:,1:].values




# Reading  Different Data sources with the help of pandas

# from io import StringIO
# import pandas as pd

# df=pd.read_csv('clients.csv')
# df.head
# print(df)