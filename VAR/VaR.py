import numpy as np 
import scipy.stats
import math
import pandas as pd 
import yfinance as yf 


T=str(input("enter valid stock name in valid short form"))
V=float(input("enter the value of portfolio in $"))
D=float(input("enter the number of days"))
SD=str(input("enter the start date in YYYY-MM-DD format"))
ED=str(input("enter end date in same format"))
C=float(input("enter your confidence level"))

print({T},{V},{D},{SD},{ED},{C})

print("\n choose which method you want to use for calculating Var choose a for historical method \n choose b for parametric method \n choose c for monte carlo simulation method")
option=str(input("choose a or b or c"))
print(f"you have selected {option}")
if option=='a':


   ticker=T
   confidence_level=C
   time=D
   portfolio_value=V

   data=yf.download(ticker,start=SD, end=ED)
   print(data)

   data['Returns']=data['Close'].pct_change().dropna()

   VaR_returns=np.percentile(data['Returns'].dropna(),(100 - C))

   VaR_value=V * VaR_returns
   print(f"--- Historical Method ---")
   print(f"Ticker: {ticker}")
   print(f"{C:g}% {D:g}-Day VaR (Return): {VaR_returns:.4%}")
   print(f"{C:g}% {D:g}-Day VaR (Dollar): ${VaR_value:,.2f}")
   print(f"This means there is a {C:g}% chance you won't lose more than ${-VaR_value:,.2f} in {D:g} day.")

elif option=='b':

  ticker=T
  confidence_level=C
  time=D
  portfolio_value=V

  data=yf.download(ticker,start=SD, end=ED)
  print(data)

  data['Returns']=data['Close'].pct_change().dropna()

  mean_returns=np.mean(data['Returns'].dropna())
  std_dev_returns=np.std(data['Returns'].dropna())
  conf_level=C/100
  z_score=scipy.stats.norm.ppf(1-conf_level)
  Var_return=mean_returns+(z_score*std_dev_returns)
  var_value= Var_return*V
  print(f"\n--- Parametric (Variance-Covariance) Method ---")
  print(f"Mean Return: {mean_returns:.6f}")
  print(f"Std Deviation: {std_dev_returns:.6f}")
  print(f"Z-Score ({C:g}%): {z_score:.3f}")
  print(f"{C:g}% {D:g}-Day VaR (Return): {Var_return:.4%}")
  print(f"{C:g}% {D:g}-Day VaR (Dollar): ${var_value:,.2f}")

elif option=='c':
  ticker=T
  confidence_level=C
  time=D
  portfolio_value=V

  num_sim=int(input('enter the number of simulations'))
  data=yf.download(ticker,start=SD, end=ED)
  print(data)

  data['Returns']=data['Close'].pct_change().dropna()

  mean_return=np.mean(data['Returns'].dropna())
  std_dev_return=np.std(data['Returns'].dropna())
  rand_z_scores = np.random.normal(size=num_sim)
  simulated_returns = mean_return + (std_dev_return* rand_z_scores)
  var_returns = np.percentile(simulated_returns,100- C)
  VaR_dollar = portfolio_value * var_returns
  print(f"\n--- Monte Carlo Method ---")
  print(f"Simulations Ran: {num_sim}")
  print(f"{C:g}% {D:g}-Day VaR (Return): {var_returns:.4%}")
  print(f"{C:g}% {D:g}-Day VaR (Dollar): ${VaR_dollar:,.2f}")

else: 
     print("Invalid option selected. Please run the program again and select a, b, or c.")