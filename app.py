import os
from flask import Flask, jsonify
app = Flask(__name__)
MESSAGE = os.environ.get(
&quot;MESSAGE&quot;,
&quot;Bienvenue sur mon application Cloud !&quot;
)
# Image publique hébergée sur Wikimedia Commons.
IMAGE_URL = (
&quot;https://commons.wikimedia.org/wiki/Special:FilePath/Datacenter.jpg&quot;
)
@app.route(&quot;/&quot;)
def home():
return f&quot;&quot;&quot;
&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;fr&quot;&gt;
&lt;head&gt;
&lt;meta charset=&quot;UTF-8&quot;&gt;
&lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1&quot;&gt;
&lt;title&gt;Mon application Cloud&lt;/title&gt;
&lt;style&gt;
body {{
font-family: Arial, sans-serif;
max-width: 850px;
margin: 40px auto;
padding: 0 18px;
color: #243447;
line-height: 1.6;
}}
h1 {{ color: #174a7e; }}
img {{
width: 100%;
max-width: 760px;
height: auto;
border-radius: 8px;
}}
.caption {{ font-size: 0.9em; color: #555; }}
&lt;/style&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;h1&gt;{MESSAGE}&lt;/h1&gt;
&lt;p&gt;Cette application Flask est développée avec GitHub Codespaces
et déployée sur Render.&lt;/p&gt;
&lt;img src=&quot;{IMAGE_URL}&quot;
alt=&quot;Baies de serveurs dans un centre de données&quot;&gt;
&lt;p class=&quot;caption&quot;&gt;
Image : Datacenter.jpg – Wikimedia Commons
(&lt;a href=&quot;https://commons.wikimedia.org/wiki/File:Datacenter.jpg&quot;
target=&quot;_blank&quot; rel=&quot;noopener&quot;&gt;source de l’image&lt;/a&gt;).
&lt;/p&gt;
&lt;p&gt;&lt;strong&gt;Version 1&lt;/strong&gt;&lt;/p&gt;
&lt;/body&gt;
&lt;/html&gt;
&quot;&quot;&quot;
@app.route(&quot;/api/health&quot;)
def health():
return jsonify(status=&quot;ok&quot;)

Page 4 sur 2

if __name__ == &quot;__main__&quot;:
port = int(os.environ.get(&quot;PORT&quot;, 5000))
app.run(host=&quot;0.0.0.0&quot;, port=port)