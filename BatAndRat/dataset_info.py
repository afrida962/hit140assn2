import pandas as pd

def plot_data():

    print("Script started...")
    
    data1_df = pd.read_csv(r"C:\Users\alfs1\Desktop\CDU\hit140\BatAndRat\dataset1.csv")
    data2_df = pd.read_csv(r"C:\Users\alfs1\Desktop\CDU\hit140\BatAndRat\dataset2.csv")

    print("Dataset 1 preview:")
    print(data1_df.head().to_string())
    print("Dataset 1 shape:")
    print(data1_df.shape)
    print("\nDataset 1 description:")
    print(data1_df.describe().to_string())
    print("\nDataset 1 info:")
    print(data1_df.info())
    print("\nDataset 1 missing values:")
    print(data1_df.isnull().sum())


    print("\nDataset 2 preview:")
    print(data2_df.head().to_string())
    print("Dataset 2 shape:")
    print(data2_df.shape)
    print("\nDataset 2 description:")
    print(data2_df.describe().to_string())
    print("\nDataset 2 info:")
    print(data2_df.info())
    print("\nDataset 2 missing values:")
    print(data2_df.isnull().sum())


# Run the function
if __name__ == "__main__":
    plot_data()