import pandas as pd
import plotly.express as px
from load_data import load_data

df=load_data()

def explore_data():

    #info about the data
    print('\n_____Bsic Info____:')
    print(df.info())

    #finding unique values in data
    print('\nUnique Regions:',df['Region_Name'].unique())
    print('\nUnique Income Groups:',df['Income_Group'].unique())

    #Statistical summary
    print(df[['Total_Gdp', 'Total_Gdp_Million', 'Gdp_Variation']].describe())

    #Average GDP region
    avg_gdp_region = df.groupby('Region_Name')['Total_Gdp_Million'].mean().reset_index()

    # Simple visualization: GDP by Region
    fig1 = px.bar(avg_gdp_region, 
                  x='Region_Name', 
                  y='Total_Gdp_Million',
                  title=' Average GDP by Region',
                  color='Region_Name',
                  text_auto='.2s')
    fig1.show()

    # GDP Growth Trend (worldwide)
    avg_gdp_year = df.groupby('Year')['Total_Gdp_Million'].sum().reset_index()
    fig2 = px.line(avg_gdp_year, 
                   x='Year', 
                   y='Total_Gdp_Million',
                   title='Global GDP Growth Over Time')
    fig2.show()

if __name__ == "__main__":
    explore_data()

