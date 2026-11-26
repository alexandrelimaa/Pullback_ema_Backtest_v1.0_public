#Libraries
import helpers as h
from datetime import time
import strategy as st
from pathlib import Path
import simulation_engine as se

#==== Strategy Paraments ====#
    #---TimeFrame--#
timeframe = '3min'
    #---Exponential Moving Average---#
short_ema = 9
long_ema = 400
    #---Time of Operation---#
session_start = time(9 , 00)          #Only for entrance
session_end = time(17 , 00)
    #---Stop Loss and Take Profit---#
stop_loss = 500
trailing_activation = 500
trailing_stop = 15         #protect with 3 ticks of distance after activation

    #--- Cost per Trade---#
cost_per_trade = 10
    #--- Asset ---#
asset = 'WINFUT'

    #---Data for the backtest---#
candle_files_pattern = "data/candles/candle_*.csv"
tick_files_pattern = "data/ticks/tick_*.csv"
#===========================#

#=== Organizing files ===#
candle_1min = h.load_all_files(candle_files_pattern)   #candle in 1min
tick_data = h.load_all_files(tick_files_pattern)            #trade by trade in the period
candle = candle_1min.resample(timeframe).agg({
    'Open' : 'first',
    'Close' : 'last',
    'Volume' : 'sum',
    'High' : 'max',
    'Low' : 'min'
})    # whatever timeframe you choose
#========================#

#=== Creating EMA's ===#
candle = st.calculate_emas(candle,short_ema,long_ema)

#=====================#

#=== Creating entry signal ===#
candle = st.calculate_signal(candle, session_start, session_end)
candle['buy_sell_price'] = candle['Open'].shift(-1)
#=============================#

#=== Simulation Loop ===#
df_trades = se.run_simulation(candle, tick_data, stop_loss, trailing_activation, trailing_stop, timeframe, cost_per_trade, asset)
#======================#

#=== Making the list ===#
output_dir = Path(__file__).resolve().parent / "outputs"
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "trades_baseline500.parquet"
df_trades.to_parquet(output_file, index=False)

print(f"Parquet salvo em: {output_file}")
# Salve the file to use in metrics
#=======================#