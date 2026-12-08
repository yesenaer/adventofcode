from pathlib import Path

import pandas as pd

 

RESOURCES = Path(__file__).parent / 'resources'

 

def create_dataframe_from_input() -> pd.DataFrame:

    df = pd.DataFrame({'number': [], 'count': []})

    with open(RESOURCES / 'day1.txt') as file:

        for line in file:

            value = int(line)

            if value not in df['number'].values:

                df = pd.concat([df, pd.DataFrame({'number': [value], 'count': [1]})], ignore_index=True)

            else:

                df.loc[df['number'] == value, 'count'] += 1

    return df

 

def first_assignment() -> int:

    df = create_dataframe_from_input()

    df.sort_values(by='count', ascending=False, inplace=True)

    return int(df['number'].iloc[0]) * int(df['number'].iloc[1]) * int(df['number'].iloc[2])

   

 

def second_assignment() -> int:

    df = create_dataframe_from_input()

    df.sort_values(by='count', ascending=True, inplace=True)

    return int(df['number'].iloc[0]) * int(df['number'].iloc[1]) * int(df['number'].iloc[2])

 

print(f'answer to assignment 1 is: {first_assignment()}')  

print(f'answer to assignment 2 is: {second_assignment()}')