#   Michael Benissan
#   CSCI-128 - Section F
#   References: Haleema "Hope" Elsayed, Owen Cornmesser, and Ari'jaye Derritt
#   Time: 5 Days

#Libarary Imports
import pandas as pd # Libaray used to read data and transform it
import matplotlib.pyplot as plt # Library used to graph data
from sklearn.model_selection import train_test_split # Library used to split data into training and testing data
from sklearn.svm import SVC # Library that imports the Support Vector Classfication Model used
from sklearn.preprocessing import StandardScaler # Library that imports the scaler used for the data
from sklearn.metrics import accuracy_score # Libracy that imports the accuracy tester for the SVC model used

def longTermFinance(financialClass, annualIncome, netIncome, yearlyInvestments): # Function to create the advice and the scenarios for eahc of the possible three classifications
    count = 1 # Used for the while Loop
    avgSubscription = 40.00 #Average cost of how much people pay for all their monthly subscriptions
    avgEatingOut = 166.00 #Average cost of how much people pay for eating per month
    investment = annualIncome * 0.125 # Recommed amount of money people should invest
    stockROI = 0.128 # Average return on investment percentage for Stocks
    bondROI = 0.015 # Average return on investment percentage for Bonds
    realEstateROI = 0.042 # Average return on investment percentage for Real Estate
    nonAdviceFinance = [netIncome] # Intialzies the scenario where the user doesn't take the function's advice
    investmentROI = 0 # Amount made if the user already invests
    adviceFinance = [netIncome + (avgSubscription + avgEatingOut + (investment * stockROI) +
                                        (investment * bondROI) + (investment * realEstateROI))] # Intializes the scenario where the user does take the function's advice
    advice = "" # Intialzies the function's advice based on user classification
    while count < 10: # To create a scernio of a 10 year future of the user's finances
        if "Stocks" in yearlyInvestments: # If the user invests in stocks
            investmentROI += yearlyInvestments["Stocks"] * stockROI
            nonAdviceFinance.append(netIncome + investmentROI)
        elif "Real Estate" in yearlyInvestments: # If the user invests in real estate
            investmentROI += yearlyInvestments["Real Estate"] * realEstateROI
            nonAdviceFinance.append(netIncome + investmentROI)
        elif "Bonds" in yearlyInvestments: # If the user invests in Bonds
            investmentROI += yearlyInvestments["Bonds"] * realEstateROI
            nonAdviceFinance.append(netIncome + investmentROI)
        else:
            nonAdviceFinance.append(netIncome)
        count += 1
    for i in range(len(nonAdviceFinance) - 1): # To create the scernio where the user does take the function's adivce
        if financialClass == 1: # If the user's classification is "1"
            advice = "Because your financial standing would be classified as '1', look into canceling any possible subscription services and/or limtiing how much you eat out per month."
            adviceFinance.append(nonAdviceFinance[i] + (avgSubscription + avgEatingOut))
        elif financialClass == 2: # If the user's classification is "2"
            advice = "Because your financial standing would be classified as '2', look into canceling any possible subscription services and/or limtiing how much you eat out per month. Maybe consider investing in Bonds, as it is a long-term but secure investment."
            adviceFinance.append(nonAdviceFinance[i] + (avgSubscription + avgEatingOut + (investment * bondROI)))
        elif financialClass == 3: # If the user's classification is "3"
            advice = "Because your financial standing would be classified as '3', look into canceling any possible subscription services and/or limtiing how much you eat out per month. Maybe consider investing in Bonds(as it is a long-term but secure investment), Stocks, and/or Real Estate."
            adviceFinance.append(adviceFinance[i] + (avgSubscription + avgEatingOut + (investment * stockROI) +
                                    (investment * bondROI) + (investment * realEstateROI)))

    return [advice, nonAdviceFinance, adviceFinance] # Returns the functions adivce, and the two scernarios as a list

def convertAdviceToGraph(plotName, nonAdviceFinace, adviceFinance): # Function to create the graph based on the two scenarios crated in the LongTermFinance function
    plt.plot(range(1,11), nonAdviceFinace, label = "No Advice") # Line plot of the scenario where the user doesn't take the advice
    plt.plot(range(1,11), adviceFinance, label = "With Advice") # Line plot of the scenario where the user does take the advice
    plt.title("Level of Financial Growth") # Graph Title
    plt.xlabel("Number of Years") # The title of the x-axis
    plt.ylabel("Net Income(in USD)") # The title of the y-axis
    plt.legend(loc="best") # The legend being put in the best location
    plt.savefig(plotName) # The name that the grpah will be saved as a file to
    plt.show() # To show the graph to the user after they input all of their data

def main(): # Where the main program is run
    def netIncomeRange(NetIncome): # Function used to help classify the different ranges for the NetIncome column of the dataset used
        if NetIncome < annualIncome * 0.1: # Low Net Income
            return 1
        elif (NetIncome >= annualIncome * 0.1) and (NetIncome < annualIncome * 0.2): # Median Net Income
            return 2
        elif NetIncome >= annualIncome * 0.2: # High Net Income
            return 3

    yearlyExpenses = {} # Intializing the dictionary that holds the user's expenditures
    yearlyInvestments = {} # Intializing the dictionary that holds the user's Stock, Bonds, or Real Estate investment
    totalInvestments = 0 # Intialzing the total amount in the user's investment account per year as zero
    totalExpenses = 0 # Intialzing the user's yearly expenses
    # Inputs for the user
    nameInput = input("Name: ")
    ageInput = int(input("Age: "))
    annualIncome = float(input("Annual Income: "))
    checkingInput = float(input("Current Amount in Checking Account: "))
    savingsInput = float(input("Current Amount in Savings Account: "))
    creditScore = input("Credit Score: ")
    while True: #To allow the user to input multiple types of investments and/or multiple types of expenditures
            investmentType = input("Any Stock, Bonds, or Real Estate investments(Type 'DONE' or 'N/A' if finsihed or not applicable): ")
            if (investmentType == "DONE") or (investmentType == "N/A"):
                break
            investmentAmount = float(input("Investment Amount Per Month: "))
            yearlyInvestments[investmentType] = investmentAmount * 12
            totalInvestments += investmentAmount * 12
    while True:
            monthlyExpensesType = input("Other Monthly Paymet Type(Type 'DONE' or 'N/A' if finsihed or not applicable): ")
            if (monthlyExpensesType == "DONE") or (monthlyExpensesType == "N/A"):
                break
            monthlyPaymentAmount = float(input("Amount Per Month: "))
            yearlyExpenses[monthlyExpensesType] = monthlyPaymentAmount * 12
            totalExpenses += monthlyPaymentAmount * 12
    netIncome = annualIncome - totalExpenses # The user's Net Income(their final income after all their expenses)


    financeFile = "financial_risk_analysis_large.csv" # Name of the dataset used for the model
    financeDataIntial = pd.read_csv(financeFile) # Reads the dataset into a dataframe
    financeData = financeDataIntial[:10000] # To only look at the first 10000 lines of the dataframe
    financeData = financeData.dropna() # Removes N/A valeus form the dataframe
    financeData["NetIncome"] = financeData["AnnualIncome"] - financeData["AnnualExpenses"] # To create a new column in the dataframe with the net income from all the data provided

    if creditScore != "N/A": # If the user's credit score is known to them or not
        if investmentType != "N/A": # If the user has investments or not
            # "Feature Reduction": Creates a new dataframe with only specfic features(columns)
            financeData = financeData[["CreditScore", "Age", "AnnualIncome", "CheckingAccountBalance", "SavingsAccountBalance",
                        "InvestmentAccountBalance", "AnnualExpenses", "LoanApproved", "NetIncome"]]
            # Creates a dictionary that will be inputted into the model
            userFinances = {"CreditScore": int(creditScore), "Age": ageInput, "AnnualIncome": annualIncome, "CheckingAccountBalance": checkingInput, "SavingsAccountBalance": savingsInput,
                        "InvestmentAccountBalance": totalInvestments, "AnnualExpenses": totalExpenses, "NetIncome": netIncome}
        else:
            financeData = financeData[["CreditScore", "Age", "AnnualIncome", "CheckingAccountBalance", "SavingsAccountBalance",
                        "AnnualExpenses", "LoanApproved", "NetIncome"]]
            userFinances = {"CreditScore": int(creditScore), "Age": ageInput, "AnnualIncome": annualIncome, "CheckingAccountBalance": checkingInput, "SavingsAccountBalance": savingsInput,
                        "AnnualExpenses": totalExpenses, "NetIncome": annualIncome - totalExpenses}
    else:
        if investmentType != "N/A":
            financeData = financeData[["Age", "AnnualIncome", "CheckingAccountBalance", "SavingsAccountBalance",
                        "InvestmentAccountBalance", "AnnualExpenses", "LoanApproved", "NetIncome"]]
            userFinances = {"Age": ageInput, "AnnualIncome": annualIncome, "CheckingAccountBalance": checkingInput, "SavingsAccountBalance": savingsInput,
                        "InvestmentAccountBalance": totalInvestments, "AnnualExpenses": totalExpenses, "NetIncome": netIncome}
        else:
            financeData = financeData[["Age", "AnnualIncome", "CheckingAccountBalance", "SavingsAccountBalance",
                        "AnnualExpenses", "LoanApproved", "NetIncome"]]
            userFinances = {"Age": ageInput, "AnnualIncome": annualIncome, "CheckingAccountBalance": checkingInput, "SavingsAccountBalance": savingsInput,
                        "AnnualExpenses": totalExpenses, "NetIncome": netIncome}

    # To change the numerical data of the NetIncome column to only inputs of 1, 2, 3 denping on secific ranges set in the netIncomeRange function
    financeData["NetIncome"] = financeData["NetIncome"].map(netIncomeRange)

    y = financeData["NetIncome"] # Looks at the NetIncome column of the dataframe(the target of the model)
    X = financeData.drop(["NetIncome"], axis=1) # Looks at the entire dataframe without the NetIncome column
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42) # Splits the dataframe into training and testing data

    # The Standard Scaler scales the data so that alrger data does not overwhelm and overtake smalelr data, leads to higher model accourancy and less model run time
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    # The SVC model to take in the information and produce an accurate prediction and classifcation
    svm = SVC(kernel='linear', C=10)
    svm.fit(X_train, y_train)
    svm_pred = svm.predict(X_test)
    predAccuracyS = accuracy_score(y_test, svm_pred)

    # Converts the intial dictionary into a dataframe using the pandas library
    financeRow = pd.DataFrame([userFinances])
    # Predicts the class with the new dataframe
    svcPredictedClass = svm.predict(financeRow)

    # Outputs the user's financial classification
    print(f"{nameInput}, based on your inputs, your predicted financial classification is {svcPredictedClass[0]}.")

    # The advice from the longTermFinance function
    userAdvice = longTermFinance(svcPredictedClass[0], annualIncome, netIncome, yearlyInvestments)[0]
    # The scenario(list) of the user not taking the longTermFinance function's advice
    nonAdviceFinance = longTermFinance(svcPredictedClass[0], annualIncome, netIncome, yearlyInvestments)[1]
    # The scenario(list) of the user taking longTermFinance function's advice into account
    adviceFinance = longTermFinance(svcPredictedClass[0], annualIncome, netIncome, yearlyInvestments)[2]
    #Outputs the advice from the longTermFinance function
    print(userAdvice)

    # Graphs the two scenarios against one another using the convertAdviceToGraph function
    convertAdviceToGraph("financePrediction", nonAdviceFinance, adviceFinance)

if __name__ == "__main__": # Only runs if this specfic file is used
    main()