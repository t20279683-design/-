import time
import httpr
import httpx
import asyncio
import aiohttp
import requests
import sys
from loguru import logger
import curl_cffi
site = r"https://api.ipify.org"
async def rust():
 start = time.time()
 async with httpr.AsyncClient() as sess:
  tasks = [sess.get(site) for i in range(3)]
  await asyncio.gather(*tasks)
 end = time.time()
 return end - start
async def http_x():
 start = time.time()
 async with httpx.AsyncClient() as sess:
   tasks = [sess.get(site) for i in range(3)]
   await asyncio.gather(*tasks)
 end = time.time()
 return end - start
async def curl():
 start = time.time()
 async with curl_cffi.AsyncSession(impersonate="chrome") as sess:
  tasks =  [sess.get(site) for i in range(3)]
  await asyncio.gather(*tasks)
 end = time.time()
 return end - start
def reqs():
 start = time.time()
 for i in range(3):
  requests.get(site)
 end = time.time()
 return end - start
async def aiohtt():
 start = time.time()
 async with aiohttp.ClientSession() as sess:
  tasks = [sess.get(site) for i in range(3)]
  await asyncio.gather(*tasks)
 end = time.time()
 return end - start
async def results():
 logger.info(fr"httpr: {await rust():.2f} секунд")
 logger.info(fr"httpx: {await http_x():.2f} секунд")
 logger.info(fr"curl_cffi: {await curl():.2f} секунд")
 logger.info(fr"requests: {reqs():.2f} секунд")
 logger.info(fr"aiohttp: {await aiohtt():.2f} секунд")
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
if __name__ == "__main__":
 asyncio.run(results())