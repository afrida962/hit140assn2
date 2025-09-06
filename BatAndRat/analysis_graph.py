import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Load the cleaned datasets
data1_df = pd.read_csv(r"C:\Users\alfs1\Desktop\CDU\hit140\BatAndRat\dataset1_cleaned.csv")
data2_df = pd.read_csv(r"C:\Users\alfs1\Desktop\CDU\hit140\BatAndRat\dataset2_cleaned.csv")

def plot_numerical_distributions(df, columns):
    for col in columns:
        plt.figure(figsize=(8, 5))
        sns.histplot(df[col], kde=True)
        plt.title(f'Distribution of {col}')
        plt.xlabel(col)
        plt.ylabel('Frequency')
        plt.show()

def plot_distribution(df, column):
    plt.figure(figsize=(8, 5))
    sns.histplot(df[column], kde=True)
    plt.title(f'Distribution of {column}')
    plt.xlabel(column)
    plt.ylabel('Frequency')
    plt.show()

def check_skewness(df, column):
    skewness = df[column].skew()
    print(f'Skewness of {column}: {skewness}')
    return skewness

def plot_categorical_distribution(df, column):
    plt.figure(figsize=(8, 5))
    sns.countplot(x=df[column])
    plt.title(f'Distribution of {column}')
    plt.xlabel(column)
    plt.ylabel('Count')
    plt.show()

def plot_risk_vs_rat_presence(df):
    plt.figure(figsize=(8, 6))
    sns.countplot(x='risk', hue='rat_period_start', data=df)
    plt.title('Risk vs. Rat Presence')
    plt.xlabel('Risk Behavior (0: Avoidance, 1: Taking)')
    plt.ylabel('Count')
    plt.legend(title='Rat Presence', labels=['No Rats', 'Rats Present'])
    plt.show()

def plot_risk_vs_habit(df):
    plt.figure(figsize=(8, 6))
    sns.countplot(x='habit', hue='risk', data=df)
    plt.title('Risk vs. Habit')
    plt.xlabel('Habit')
    plt.ylabel('Count')
    plt.legend(title='Risk Behavior', labels=['Avoidance', 'Taking'])
    plt.xticks(rotation=45)
    plt.show()


if __name__ == "__main__":

    plot_numerical_distributions(data1_df, ['bat_landing_to_food', 'seconds_after_rat_arrival', 'hours_after_sunset'])
    plot_distribution(data1_df, 'bat_landing_to_food')
    check_skewness(data1_df, 'bat_landing_to_food')
    plot_categorical_distribution(data1_df, 'season')
    plot_risk_vs_rat_presence(data1_df) 
    plot_risk_vs_habit(data1_df)   
