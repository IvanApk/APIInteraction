import time
from libs.openexchange import OpenExchangeClient

APP_ID = "36fdd88270c54267846c925eee371fb3"

client = OpenExchangeClient(APP_ID)

usd_amount = 1000
start = time.time()
ars_amount = client.convert(usd_amount, "USD", "ARS")
end = time.time()

print(end-start)
print(f"USD{usd_amount} is ARS{ars_amount:.2f}")



