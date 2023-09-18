import ccxt.pro as ccxt
import nexo

import config

blockchaincom  = ccxt.blockchaincom({
  'secret': config.BLOCKCHAINCOM_SECRET
})
account_balance = blockchaincom.fetch_balance()
print(account_balance)
flag = 1

nexo_client = nexo.Client(config.NEXO_API_KEY, config.NEXO_API_SECRET)
print(nexo_client.get_account_balances())

flag = 0




