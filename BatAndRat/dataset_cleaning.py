import pandas as pd

# Load the datasets
data1_df = pd.read_csv(r"C:\Users\alfs1\Desktop\CDU\hit140\BatAndRat\dataset1.csv")
data2_df = pd.read_csv(r"C:\Users\alfs1\Desktop\CDU\hit140\BatAndRat\dataset2.csv")

def dataset_2_drop_duplicate():
    # Drop duplicates in Dataset 2
    data2_df.drop_duplicates(inplace=True)
    data2_df.to_csv(r"C:\Users\alfs1\Desktop\CDU\hit140\BatAndRat\dataset2_cleaned.csv", index=False)

def dataset_1_missing_value():
    # Fill missing values in 'habit' column in Dataset 1 (Avoid inplace=True to prevent chained assignment)
    global data1_df
    data1_df['habit'] = data1_df['habit'].fillna('Unknown')

def dataset_1_drop_duplicate():
    # Drop duplicates in Dataset 1
    global data1_df
    data1_df.drop_duplicates(inplace=True)

def dataset_1_outlier_removal():
    # Check for outliers in 'bat_landing_to_food' column using IQR method
    global data1_df
    Q1 = data1_df['bat_landing_to_food'].quantile(0.25)
    Q3 = data1_df['bat_landing_to_food'].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    data1_df.drop(data1_df[(data1_df['bat_landing_to_food'] < lower_bound) | (data1_df['bat_landing_to_food'] > upper_bound)].index, inplace=True)

def dataset_1_convert_data():
    # Convert 'start_time' and 'sunset_time' to datetime
    global data1_df 
    data1_df['start_time'] = pd.to_datetime(data1_df['start_time'], format='%d/%m/%Y %H:%M')
    data1_df['sunset_time'] = pd.to_datetime(data1_df['sunset_time'], format='%d/%m/%Y %H:%M')

    # Ensure categorical columns are in the right format
    data1_df['season'] = data1_df['season'].astype('category')
    data1_df['risk'] = data1_df['risk'].astype('category')
    data1_df['reward'] = data1_df['reward'].astype('category')

def dataset_1_save_cleaned():

    global data1_df
    data1_df.to_csv(r"C:\Users\alfs1\Desktop\CDU\hit140\BatAndRat\dataset1_cleaned.csv", index=False)

if __name__ == "__main__":
    dataset_2_drop_duplicate()
    dataset_1_missing_value()
    dataset_1_drop_duplicate()
    dataset_1_outlier_removal()
    dataset_1_convert_data()
    dataset_1_save_cleaned()
