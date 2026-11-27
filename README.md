# Pullback EMA Backtest public version
# Table of Contents

1. **Overview**
2. **Market Data**
3. **Strategy**
4. **Backtest Methodology and Experiments**
5. **Experiments**
6. **Limits and Lessons Learned**
7. **Conclusion**

# 1.Overview
**Objective:**
   This project aims to develop a systematic trading strategy based on the combination of two exponential moving averages.
  This is a public verison of a original project. It was created to provide access to the project's methodology, development process, and results while preserving the confidentiality and information contained in the original respository.

# 2.Market Data
**Market:**
- Symbol: WINFUT 
- Exchange/Market: B3 - Brasil
- Contract: Mini Indice Futuro
- Trading Hours: 09:00 to 18:00  UTC-3 (BRT).

**Historical Data:**
- Period Analyzed: 08-18-2026 to 11-09-2026
- Data Source: Profit Pro (Neologica Trading Plataform).

# 3.Strategy

**Strategy Concept:**
This Startegy is designed to identify market pullbacks and initiate long or short positions in the direction of the prevailing trend.

Indicators:
- Indicator 1 -  Short Exponencial Moving Average:
  - Purpose: Identify pullbacks and entry timing.
  - Calculation: X periods Exponencial Moving Average ( EMA ).
  - Role in Strategy: The shorter EMA is a reference price level to identifying pullbakcs within the prevailing trend. The interactions between price and EMA is used as entry condition.

- Indicator 2 - Long Exponencial Moving Average :
  - Purpose: Identify a prevailing trend
  - Calculation: X period Exponencial Moving Average ( EMA ).
  - Role in Strategy: The longer EMA is as long-term trend filter. When the price is trading above the EMA the market is considered in a uptrend. Conversely, when the price is trading below the EMA, the market is considered to be in a downtrend.

**Entry Logic:**

  Long entry: 
  1. Price higher then long EMA
  2. Interation in price and short EMA
  3. Bullish candle in the interaction ( confirmation candle ) or Bullish candle in the next candle, after the interation with the short EMA

  -  A long or buy trade is decided based on the trading price being above the long EMA, after a pullback that is featured by a interaction between the price and the short EMA, a bullish candle in the interaction or in the next candle after the interaction is required for a long trade entry.
  
  Short entry:
  1. Price lower then long EMA
  2. Interation in price and short EMA 
  3. Bearish candle in the interaction ( confirmation candle ) or Bearish candle in the next candle, after the interation
   
  -  A short or sell trade is decided based on a trading price under the long EMA, after a pullback that is featured by a interaction between the price and the short EMA, a bearish candle in the interaction or in the next candle after the interaction is required for a short trade entry.
   
**Exit & Risk Management:**

   Stop Loss:
  - It's applied immediately after entering a position
  
   Trailing Stop:
  - The trailing stop is activated once the position reaches "X" points of unrealized profit. After activation, the stop loss is replaced in "Y" poits away from the current best price reached by the position. The operation can only be close when the price hit or pass the previous stop loss.
    For long positions the best price is the highest price reached after initializing the trade.
    For short positions the best price is the lowest price reached after initializing the trade.
    This mechanism aims to protect part of the accumalted profit while still giving the position room to continue moving in the expect direction.

# 4. Backtest Methodology 

**Objective:**
- The objective of the backtest was to evaluate the historical performance of the trading strategy and access: profitability, risk, and consistency under predefined trading and execution rules.
- The backtest is designed to measure key performance metrics such as total return, win rate, risk-reward, drawdown, and the overall behavior of the strategy across the selected historical period.

**Method:**
Methodology: OFAT ( One Factor At a Time )
- The backtest applies entry, exit and risk-management rules described in the sections to historical market data.
- All trades are generated systematically according to the defined strategy rules, without manual intervention.
- The backtest was designed to reproduce the logic that would later be implemented in the automated trading system allowing the results to serve as basis to develop of a trading robot.

# 5.Experiments

**Hypothesis:**
  The strategy performance may be sensitive to the choice of entry-timeframes and risk-management of the position. Therefore, diferent combination of parameters to analyse and determine whether changes in timeframe, stop loss, trailing activation and trailing stop could improve or not the strategy performance.
  
  **Baseline configuration**:
  - Timeframe: 3 minutes
  - Stop loss: 500 points
  - Trailing activation: 500 points
  - Trailing stop distance: 15 points

|    Descricption    |    Metrics   |
| -----------------: | -----------: | 
| Total Trades       |          162 | 
| Win Rate           |       45.68% | 
| Expectancy         |       -58.49 | 
| Profit Factor      |         0.79 | 
| Net Profit         |   -9,475 pts | 
| Maximum Drawdown   |   12,915 pts | 
| Average Trade      |   -58,49 pts | 

This configuration was used as a data-base to determ if this change would be to a upgrade in the strategy performance or a downgrade.

**OFAT:**
As Explained before in the Methodology, One factor change at a time to analyse if the change would impact positively the strategy.
In Total was tried and tested more than 40 different parameters and combinations.
As Before said the parameters and combiantion won't be revealed. besides the baseline configuration.

**Results:**

After all the combinations in parameters was formulated a in-sample, and two diferent out of sample:

|       #         | Net Profit | Profit Factor |  Win Rate |
| ---------------:| ----------:| ------------: | --------: |
|   In Sample     |  6,355 pts |      1.81     |   77.08%  |
| Out of Sample 1 |    735 pts |      1.04     |   65.82%  |
| Out of Sample 2 |    197 pts |      1.01     |   65.38%  |

Within the last run of the backtest robot in the Out_of_Sample 2.0, it's possible to understand that this strategy is in a overfitting setup.
A overfitting setup is based with a high and really interesting result in the in-sample, but in a out of sample, comprove that it only worked by a coincidence.
The backtest and the robot developped utilizing this code and this stratrgy isn't realible with out any further tests.

# 6. Limitations and Lessons Learned

 After months of working on this project, I have come to recognize several mistakes and methodological inconsistencies in both the research process and the way I initially approached the problem.
When I first started coding and designing the backtesting methodology, I had limited knowledge and experience in quantitative research and strategy evaluation. As a result, a significant part of the development process relied on trial and error, making adjustments based on what seemed to work rather than following a clearly defined methodology from the beginning.
Looking back, I can identify several aspects of the project that I would approach differently in future implementations.
The following are the main limitations and methodological improvements I would consider in a future version of this projec

  - More clear goal
  - Define the Methodoly before begin coding
  - Have a larger dataset
  - Compare a backtest code with a forwardtest 
  - Note all the decisions for a better traceability
  - Be more carefull with overfitting

# 7. Conclusion

This project represents a backtest development and research of algorithmic trading strategie.
Throughout its development, the main objective was to build, test, and evaluate a systematic trading approach, combining programming, market data analysis, and quantitative methods.
Beyond the implementation itself, this project provided valuable insights into strategy development, risk management, and the importance of evaluating performance under different market conditions.
The project also highlights the importance of continuous research and improvement. Future developments may include additional filters, dynamic risk management, further robustness testing, and performance analysis using larger datasets.
Within all it can be conclued that the backtest and trading strategy are in a overfitting situation, caused by repeated tests trying to find a magic and perfect combination.
This Trading strategy should not be used to any market operations without any further data analysis and extra tests.
