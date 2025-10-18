import pandas as pd

def load_data():
    file_path='data/World_data.csv'
    df=pd.read_csv(file_path, sep=';' , on_bad_lines='skip')
    print('Csv file loaded successfully')

    #First five Rows
    print('\n First five rows of the data:')
    print(df.head())

    #Check column names
    print('\nCloumn names bfore cleaning the data:')
    print(df.columns.tolist())

    #Clean column names
    df.columns=[col.strip().replace(' ','_').title() for col in df.columns]
    print('\nColumns names after cleaning:')
    print(df.columns.tolist())

    #handle missing values
    print('\nMissing values before cleaning:')
    print(df.isnull().sum())

    df=df.fillna(0)

    #Check the data types
    print('\nData types:')
    print(df.dtypes)

    #Coverting the numerical columns stored as text
    for col in df.columns:
        if df[col].dtype == 'object':
            try:
                df[col] = pd.to_numeric(df[col])
            except:
                pass 

    #Returning cleaned Data Frame
    print('\nData cleaning completed!')
    print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

    return df

if __name__ == '__main__':
    df=load_data()
 


