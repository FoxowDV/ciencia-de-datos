import numpy as np
import pandas as pd
from scipy import stats

# Get the data and set the index as the first column
pipol_url = "https://raw.githubusercontent.com/FoxowDV/workfiles/refs/heads/main/pipol_datos.csv"
data = pd.read_csv(pipol_url, index_col = [0])

# Rename the columns
data.columns = ["age", "sex", "income", "height", "city", "education", "children"]

# Get misspelled values
print(set(data['sex']))
print(set(data['city']))
print(set(data['education']))

# Fix misspelled values
data['education'] = data['education'].replace({
    'pHd': 'PhD',
    'Bachelors': 'Bachelor',
    'Bacherlor': 'Bachelor',
    'mastre': 'Master'
})

# Elim nan
def eliminar_nan(df, columns):
    for column in columns:
        moda = df[column].mode()[0]
        df[column] = df[column].fillna(moda)

eliminar_nan(data, ['sex', 'city', 'education'])

# Post fix check
print(set(data['sex']))
print(set(data['city']))
print(set(data['education']))

def elimina_negativos(df, columns):
    for column in columns:
        df[column] = df[column].apply(lambda x: 0 if x < 0 else x)

elimina_negativos(data, ["age", "income", "children"])
print(data)


def arregla_outliers(df, columns, threshold=2):
    for column in columns:        
        z_scores = np.abs(stats.zscore(df[column], nan_policy='omit'))
        media = df[column].median()
        df.loc[z_scores > threshold, column] = media

arregla_outliers(data, ['age', 'income'])
print(data)
