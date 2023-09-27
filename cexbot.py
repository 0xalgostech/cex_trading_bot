import ccxt
import nexo
from asyncio import run
import time

import config

async def main():
	# trading amount by btc
	trade_volume = 0.0005

	#price difference by percent
	price_difference = 0.1

	#pair names
	pair = "BTC/GBP"
	nexo_client = nexo.Client(config.NEXO_API_KEY, config.NEXO_API_SECRET)
	blockchaincom  = ccxt.blockchaincom({
		'apiKey': config.BLOCKCHAINCOM_API_KEY, 
		'secret': config.BLOCKCHAINCOM_SECRET,
	})

	while True:
		try:
			nexo_balance = nexo_client.get_account_balances()
			print(nexo_balance)
			blockchaincom_balance = blockchaincom.fetch_balance()
			print(blockchaincom_balance)
			
			nexo_buy_price = float(nexo_client.get_price_quote(pair, 1, "buy")['price'])
			nexo_sell_price = float(nexo_client.get_price_quote(pair, 1, "sell")['price'])

			print(f"Buy: {nexo_buy_price}");	
			print(f"Sell: {nexo_sell_price}");	

			blockchaincom_ticker = float(blockchaincom.fetch_ticker(pair)['last'])
			
			if nexo_buy_price > blockchaincom_ticker * (100 + price_difference) / 100:
				nexo_client.place_order(pair, "sell", "market", trade_volume)
				blockchaincom.create_order(pair, 'market', 'buy', trade_volume)
				
			if nexo_sell_price < blockchaincom_ticker * (100 - price_difference) / 100:
				nexo_client.place_order(pair, "buy", "market", trade_volume)
				blockchaincom.create_order(pair, 'market', 'sell', trade_volume)
		except Exception as e:
			...
		time.sleep(1)

run(main())




