import sys
sys.stdout.reconfigure(encoding='utf-8')
import requests
base_url = "https://tiktok-scraper7.p.rapidapi.com/"

headers = {
	"x-rapidapi-key": "aa34617cd1msh8a0c50d1c7a56c5p134dcfjsne498f4fcda05",
	"x-rapidapi-host": "tiktok-scraper7.p.rapidapi.com"
}

print("===Tiktok video downloader===")
print("// Nama output adalah nama hasil file yang telah di download")

vd = input("Masukkan link: ")
nama = input("Masukkan nama output: ")
file_hasil = f"{nama}.mp4"

def tiktok(link):
 url = f"{base_url}/?url={link}"
 url = requests.get(url, headers=headers)
 return(url.json())

tiktok_link = vd
tiktok(tiktok_link)
info_data = tiktok(tiktok_link)

if info_data:
  id = info_data['data']['id']
  vidio = info_data['data']['wmplay']
  print(f"Video id: {id}")
  print("Downloading vidio........")
  vidio_hasil = requests.get(vidio)
  with open(file_hasil, 'wb') as f:
    f.write(vidio_hasil.content)

print("Download berhasill..")
