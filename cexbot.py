import ccxt.pro
import nexo
from asyncio import run

import config

async def main():

	blockchaincom  = ccxt.pro.blockchaincom({
		'apiKey': config.BLOCKCHAINCOM_API_KEY, 
		'secret': config.BLOCKCHAINCOM_SECRET
	})
	account_balance = await blockchaincom.fetch_balance()
	print(account_balance)
	await blockchaincom.close()
	flag = 1

	nexo_client = nexo.Client(config.NEXO_API_KEY, config.NEXO_API_SECRET)
	print(nexo_client.get_account_balances())

	flag = 0

run(main())




