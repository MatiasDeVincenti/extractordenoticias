from newspaper import Article

url = "https://www.lanacion.com.ar/politica/sesion-en-el-senado-contra-el-veto-de-milei-a-la-ley-de-atn-en-vivo-ultimas-noticias-nid18092025/" 

articulo = Article(url)
articulo.download()
articulo.parse()

print(articulo.title)
print(articulo.publish_date)
print(articulo.authors)
print(articulo.text)