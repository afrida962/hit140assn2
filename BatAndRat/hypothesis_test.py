import numpy as np
import pandas as pd
from scipy.stats import t, ttest_ind

def perform_hypothesis_test(df):
    risk_group = df[df['risk'] == 1]['bat_landing_to_food'] 
    no_risk_group = df[df['risk'] == 0]['bat_landing_to_food'] 


    print(f"Number of bats with risk-taking behavior: {len(risk_group)}")
    print(f"Number of bats with risk-avoidance behavior: {len(no_risk_group)}")

    if len(risk_group) == 0 or len(no_risk_group) == 0:
        print("Error: One of the groups is empty, cannot perform hypothesis test.")
        return


    t_stat, p_value = ttest_ind(risk_group, no_risk_group, equal_var=False)


    print(f"T-Statistic: {t_stat}")
    print(f"P-Value: {p_value}")


    mean_risk_group = np.mean(risk_group)
    mean_no_risk_group = np.mean(no_risk_group)
    std_risk_group = np.std(risk_group, ddof=1)
    std_no_risk_group = np.std(no_risk_group, ddof=1)
    n_risk_group = len(risk_group)
    n_no_risk_group = len(no_risk_group)

 
    SE_diff = np.sqrt((std_risk_group**2 / n_risk_group) + (std_no_risk_group**2 / n_no_risk_group))


    df_ = min(n_risk_group - 1, n_no_risk_group - 1)


    t_star = t.ppf(1 - 0.025, df_)


    CI_lower = (mean_risk_group - mean_no_risk_group) - t_star * SE_diff
    CI_upper = (mean_risk_group - mean_no_risk_group) + t_star * SE_diff

    # Print Confidence Interval
    print(f"95% Confidence Interval for the difference in means: ({CI_lower}, {CI_upper})")

    # Hypothesis Test Conclusion based on p-value
    if p_value < 0.05:
        print("Reject the null hypothesis: Risk behavior is significantly influenced by rats' presence.")
    else:
        print("Fail to reject the null hypothesis: Risk behavior is not significantly influenced by rats' presence.")

    # Confidence Interval Interpretation
    if CI_lower > 0 or CI_upper < 0:
        print("The confidence interval does not include 0, suggesting a significant difference in risk behavior.")
    else:
        print("The confidence interval includes 0, suggesting no significant difference in risk behavior.")


if __name__ == "__main__":
    # Load the cleaned dataset
    data1_df = pd.read_csv(r"C:\Users\alfs1\Desktop\CDU\hit140\BatAndRat\dataset1_cleaned.csv")
    perform_hypothesis_test(data1_df)
