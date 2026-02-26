

from fyers_apiv3 import fyersModel
import datetime as dt
import pandas as pd
client_id = 'ZIH4QO7Q9A-100'
with open('access.txt', 'r') as file:
    access_token = file.read().strip()

# Initialize the FyersModel instance with your client_id, access_token, and enable async mode
fyers = fyersModel.FyersModel(client_id=client_id, is_async=False, token=access_token, log_path="")

# data = {
#     "symbol":"NSE:SBIN-EQ",
#     "resolution":"D",
#     "date_format":"1",
#     "range_from":"2023-01-01",
#     "range_to":"2023-12-31",
#     "cont_flag":"1"
# }

# response = fyers.history(data=data)
# print(response)

def fetchOHLC(ticker,interval,duration):
    """extracts historical data and outputs in the form of dataframe"""
    instrument = ticker
    data = {"symbol":instrument,"resolution":interval,"date_format":"1","range_from":dt.date.today()-dt.timedelta(duration),"range_to":dt.date.today(),"cont_flag":"1",'oi_flag':"1"}
    sdata=fyers.history(data)
    # print(sdata)
    sdata=pd.DataFrame(sdata['candles'])
    # Check if 'oi' column exists (7 columns)
    if sdata.shape[1] == 7:
        sdata.columns=['date','open','high','low','close','volume','oi']
    else:
        sdata.columns=['date','open','high','low','close','volume']
    sdata['date']=pd.to_datetime(sdata['date'], unit='s')
    sdata.date=(sdata.date.dt.tz_localize('UTC').dt.tz_convert('Asia/Kolkata'))
    sdata['date'] = sdata['date'].dt.tz_localize(None)
    sdata=sdata.set_index('date')
    return sdata

# data=fetchOHLC("NSE:SBIN-EQ",'1',1000)
# print(data)

def gethistory(symbol1,type,duration):
    symbol = f"NSE:{symbol1}-{type}"
    start = dt.date.today() - dt.timedelta(duration)
    end = dt.date.today()
    all_data = []
    while start <= end:
        end2 = min(start + dt.timedelta(60), end)
        data = {
            "symbol": symbol,
            "resolution": "1",
            "date_format": "1",
            "range_from": start,
            "range_to": end2,
            "cont_flag": "1",
            "oi_flag": "1"
        }
        try:
            response = fyers.history(data)
            candles = response.get('candles', [])
            if candles:
                all_data.extend(candles)
        except Exception as e:
            print(f"Error fetching data for {start} to {end2}: {e}")
        start = end2 + dt.timedelta(1)

    if not all_data:
        return pd.DataFrame()  # Return empty DataFrame if no data

    df = pd.DataFrame(all_data)
    # Handle columns based on presence of 'oi'
    if df.shape[1] == 7:
        df.columns = ['date', 'open', 'high', 'low', 'close', 'volume', 'oi']
    else:
        df.columns = ['date', 'open', 'high', 'low', 'close', 'volume']
    df['date'] = pd.to_datetime(df['date'], unit='s')
    df.date = (df.date.dt.tz_localize('UTC').dt.tz_convert('Asia/Kolkata'))
    df['date'] = df['date'].dt.tz_localize(None)
    df = df.set_index('date')
    return df


# data=gethistory('NIFTYBANK','INDEX',2000)
# print('final')
# print(data)
# print('last')


data = {
    "symbols":"NSE:SBIN-EQ,NSE:IDEA-EQ"
}

response = fyers.quotes(data=data)
print(response)



data = {
    "symbol":"MCX:GOLDPETAL26FEBFUT",
    "ohlcv_flag":"1"
}

response = fyers.depth(data=data)
print(response)


data = {
    "symbol":"NSE:TCS-EQ",
    "strikecount":10,
    "timestamp": "1777370400"
}
response = fyers.optionchain(data=data);
print(response)

# Convert option chain to DataFrame
df_options = pd.DataFrame(response['data']['optionsChain'])
print("\nOptions Chain DataFrame:")
print(df_options)
df_options.to_csv('option_chain.csv')

# Additional data extraction (if needed)
print("\nExpiry Dates:")
df_expiry = pd.DataFrame(response['data']['expiryData'])
print(df_expiry)

print("\nIndia VIX Data:")
print(pd.Series(response['data']['indiavixData']))

print(f"\nTotal Call OI: {response['data']['callOi']}")
print(f"Total Put OI: {response['data']['putOi']}")