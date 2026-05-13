import sqlite3
import pandas as pd
from main import df

conn = sqlite3.connect("spotify.db")
df.to_sql("spotify", conn, if_exists="replace", index=False)

sorgu1 = """SELECT track_name, artists, popularity, track_genre FROM spotify ORDER BY popularity DESC LIMIT 10"""
print("En Populer Şarkı-10")
print(pd.read_sql(sorgu1,conn))

sorgu2 = """SELECT track_genre, ROUND(AVG(popularity),2) as ort_populerlik, COUNT(*) as sarki_sayisi FROM spotify GROUP BY track_genre ORDER BY ort_populerlik DESC LIMIT 10"""
print("\n Türe Göre Ortalama")
print(pd.read_sql(sorgu2,conn))

sorgu3 = """SELECT track_genre,ROUND(AVG(energy),3)as ort_enerji,ROUND(AVG(danceability),3) as ort_dans FROM spotify GROUP BY track_genre ORDER BY ort_enerji DESC LIMIT 10"""
print("\n En Enerjik Tür")
print(pd.read_sql(sorgu3,conn))

sorgu4 = """SELECT explicit, COUNT(*) as sarki_sayisi,ROUND(AVG(popularity),2) as ort_populerlik FROM spotify GROUP BY explicit"""
print("\İÇERİK ANALİZİ")
print(pd.read_sql(sorgu4,conn))

sorgu5 = """SELECT artists, COUNT(*) as sarki_sayisi, ROUND(AVG(popularity),2) as ort_populerlik FROM spotify GROUP BY artists ORDER BY sarki_sayisi DESC LIMIT 10"""

print("\n--- EN ÇOK ŞARKISI OLAN 10 SANATÇI ---")
print(pd.read_sql(sorgu5, conn))

conn.close()
