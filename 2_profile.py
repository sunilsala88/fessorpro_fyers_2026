

from fyers_apiv3 import fyersModel
import pandas as pd

# Replace these values with your actual API credentials
client_id = 'ZIH4QO7Q9A-100'
with open('access.txt', 'r') as file:
    access_token = file.read().strip()

# Initialize the FyersModel instance with your client_id, access_token, and enable async mode
fyers = fyersModel.FyersModel(client_id=client_id, token=access_token,is_async=False, log_path="")

# Make a request to get the funds information
response = fyers.funds()
print(response)
print('-------')


response = fyers.holdings()
print(response)

print('-------')
response = fyers.tradebook()
print(response)

trade_df=pd.DataFrame(response.get('tradeBook'))
print(trade_df)



print('-------')
ord=fyers.orderbook()
print(ord)
order_df=pd.DataFrame(ord.get('orderBook'))
print(order_df)


print('-------')
pos=fyers.positions()
pos_df=pd.DataFrame(pos.get('netPositions'))
print(pos_df)