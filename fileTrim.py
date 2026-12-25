if __name__ == "__main__":
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    from sklearn.model_selection import train_test_split
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.svm import SVC
    from sklearn.preprocessing import StandardScaler
    from sklearn.metrics import accuracy_score
    accounts = {}
    yearlyExpenses = {}
    yearlyInvestments = {}
    totalInvestments = 0
    totalExpenses = 0
    nameInput = input("Name: ")
    ageInput = int(input("Age: "))
    employmentInput = input("Employment Staus(Employed, Self-Employed, or Unemployed): ")
    maritalInput = input("Martial Status(Single, Divorced, or Widowed): ")
    annualIncome = float(input("Annual Income: "))
    checkingInput = float(input("Current Amount in Checking Account: "))
    savingsInput = float(input("Current Amount in Savings Account: "))
    creditScore = int(input("Credit Score: "))
    accounts = {"CheckingAccountBalance": checkingInput, "SavingsAccountBalance": savingsInput}
    while True:
            investmentType = input("Type of Investment(Type 'DONE' or 'N/A' if finsihed or not applicable): ")
            if (investmentType == "DONE") or (investmentType == "N/A"):
                break
            investmentAmount = float(input("Investment Amount Per Month: "))
            yearlyInvestments[investmentType] = investmentAmount * 12
            totalInvestments += investmentAmount
    accounts["InvestmentAccountBalance"] = totalInvestments
    while True:
            monthlyExpensesType = input("Other Monthly Paymet Type(Type 'DONE' or 'N/A' if finsihed or not applicable): ")
            if (monthlyExpensesType == "DONE") or (monthlyExpensesType == "N/A"):
                break
            monthlyPaymentAmount = float(input("Amount Per Month: "))
            yearlyExpenses[monthlyExpensesType] = monthlyPaymentAmount * 12
            totalExpenses += monthlyPaymentAmount * 12
    loanInput = int(input("Do you have any current loans(1- Yes & 0 - No): "))


    userFinances = {"Age": ageInput, "AnnualIncome": annualIncome, "CheckingAccountBalance": checkingInput, "SavingsAccountBalance": savingsInput,
                    "InvestmentAccountBalance": totalInvestments, "AnnualExpenses": totalExpenses, "LoanApproved": loanInput}

    financeFile = "financial_risk_analysis_large.csv" # Name of the dataset
    financeData = pd.read_csv(financeFile) # Reads the dataset into a dataframe
    financeData = financeData[:10000] # To only look at the first 10000 lines of the dataframe
    # Removes N/A valeus form the dataframe
    financeData = financeData.dropna()

    with open("financial_risk_analysis_large.csv", "r") as file:
        labels = file.readline().split(",")
        for i in labels:
            if i not in userFinances:
               financeData = financeData.drop([i], axis=1)
        finance = [x.strip().split(",") for x in file.readlines()]
        dataPoints = [finance[0].index("CreditScore")]
        print(dataPoints)



    print(financeData.head())

    # Removing the itnial non-numerical columns
    financeData = financeData.drop(['OtherInsurancePolicies'], axis=1)
    financeData = financeData.drop(['NetWorth'], axis=1)
    financeData = financeData.drop(['JobTenure'], axis=1)
    financeData = financeData.drop(['AnnualBonuses'], axis=1)
    financeData = financeData.drop(['AnnualExpenses'], axis=1)
    financeData = financeData.drop(['MonthlyHousingCosts'], axis=1)
    financeData = financeData.drop(['MonthlyTransportationCosts'], axis=1)
    financeData = financeData.drop(['MonthlyFoodCosts'], axis=1)
    financeData = financeData.drop(['MonthlyHealthcareCosts'], axis=1)
    financeData = financeData.drop(['MonthlyEntertainmentCosts'], axis=1)
    financeData = financeData.drop(['DebtToIncomeRatio'], axis=1)
    financeData = financeData.drop(['UtilityBillsPaymentHistory'], axis=1)

    # To get the expressions of each non-numerial column and convert the data to booleans
    financeData = pd.get_dummies(financeData)

