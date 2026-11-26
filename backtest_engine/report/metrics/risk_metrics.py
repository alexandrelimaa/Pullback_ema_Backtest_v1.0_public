#Risk metrics, everything to understand how bad it could be
from metrics import period_metrics as pm
import pandas as pd


def accumulated_profit(df):
    """Accumulated profit, starting at zero."""
    df = df.sort_values('entry_time').reset_index(drop=True)
    accumulated = df['profit'].cumsum()

    result = pd.DataFrame({
        'accumulated_profit': [0] + accumulated.tolist(),
        'entry_time': [df['entry_time'].iloc[0] - pd.Timedelta(nanoseconds=1)]
                      + df['entry_time'].tolist()
    })
    return result


def highest_profit(df):
    """Highest accumulated profit, starting at zero."""
    df = df.sort_values('entry_time').reset_index(drop=True)
    accumulated = df['profit'].cumsum()

    highest = accumulated.cummax().clip(lower=0)
    return max(0, highest.max()) if not highest.empty else 0


def drawdown(df):
    """Drawdown from the accumulated profit peak, starting at zero."""
    df = df.sort_values('entry_time').reset_index(drop=True)
    accumulated = df['profit'].cumsum()

    # O pico máximo inclui o zero inicial.
    highest = accumulated.cummax().clip(lower=0)
    drawdown_values = highest - accumulated

    result = pd.DataFrame({
        'drawdown': [0] + drawdown_values.tolist(),
        'entry_time': [df['entry_time'].iloc[0] - pd.Timedelta(nanoseconds=1)]
                      + df['entry_time'].tolist()
    })
    return result


def streak_losses(df):
    """Streak losses per trade"""
    df = df.sort_values('entry_time').reset_index(drop=True)
    current_steak = 0
    max_steak = 0
    for index, row in df.iterrows():
        if row['profit'] < 0:
            current_steak += 1
            if current_steak > max_steak:
                max_steak = current_steak
        else:
            current_steak = 0
    return max_steak

def sharpe_ratio(df):
    """Sharpe ratio"""
    profit_series = pm.daily_profit(df)['profit']
    value_average = profit_series.mean()
    value_deviation = profit_series.std()
    result = value_average/value_deviation
    return result

def sortino_ratio(df):
    """Sortino ratio"""
    profit_series = pm.daily_profit(df)['profit']
    value_average = profit_series.mean()
    negative_days = profit_series[profit_series < 0]
    value_deviation = negative_days.std()
    result = value_average / value_deviation
    return result