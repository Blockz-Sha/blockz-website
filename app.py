import os
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Blockz</title>
<style>
body, html {margin:0; padding:0; height:100%; overflow:hidden; background:#0a0a1a; font-family:Arial; color:white;}
.center-content {position:absolute; top:50%; left:50%; transform:translate(-50%, -50%); text-align:center; z-index:10;}
.center-content h1 {font-size:64px; text-shadow:0 0 10px #fff,0 0 20px #0ff,0 0 30px #0ff,0 0 40px #0ff; margin-bottom:20px;}
.center-content a {display:inline-block; margin:0 15px; padding:10px 20px; border:2px solid white; border-radius:10px; text-decoration:none; color:white; font-weight:bold; transition:0.3s;}
.center-content a:hover {background:white; color:#0a0a1a;}
canvas#snowCanvas {position:fixed; top:0; left:0; width:100%; height:100%; pointer-events:none;}
</style>
</head>
<body>
<canvas id="snowCanvas"></canvas>
<div class="center-content">
<h1>Blockz</h1>
<a href="https://www.roblox.com/users/4046352219/profile" target="_blank">Roblox</a>
<a href="https://steamcommunity.com/profiles/76561199387920317/" target="_blank">Steam</a>
</div>
<script>
const canvas=document.getElementById('snowCanvas'); const ctx=canvas.getContext('2d');
let width=canvas.width=window.innerWidth; let height=canvas.height=window.innerHeight;
window.addEventListener('resize',()=>{width=canvas.width=window.innerWidth;height=canvas.height=window.innerHeight;});
class Snowflake {constructor(){this.reset();} reset(){this.x=Math.random()*width;this.y=Math.random()*height;this.size=Math.random()*3+2;this.speed=Math.random()*1+0.5;this.wind=Math.random()*1-0.5;} update(){this.y+=this.speed; this.x+=this.wind; if(this.y>height||this.x>width||this.x<0){this.reset();this.y=0;}} draw(){ctx.beginPath();ctx.arc(this.x,this.y,this.size,0,Math.PI*2);ctx.fillStyle="white";ctx.fill();}}
const snowflakes=[]; for(let i=0;i<200;i++){snowflakes.push(new Snowflake());}
function animate(){ctx.clearRect(0,0,width,height); snowflakes.forEach(f=>{f.update();f.draw();}); requestAnimationFrame(animate);}
animate();
</script>
</body>
</html>"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
