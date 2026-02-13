from flask import Flask , render_template , request, redirect ,url_for
import random
used=[]
now=0

app = Flask(__name__)
mistery=random.randint(1,99)
print(mistery)
lives=11
@app.route("/")
def index() :
    return render_template("index.html", active="home")

@app.route("/gameplay")
def gameplay() :
    return render_template("gameplay.html", active="game")

@app.route("/history")
def history() :
    return render_template("history.html", active="history")

@app.route("/rules")
def rules() :
    return render_template("rules.html", active="rules")

@app.route("/secret")
def secret() :
    return render_template("dontpres.html")

@app.route("/tips")
def tips() :
    return render_template("tipes.html", active="tips")

@app.route("/gues",methods=["POST","GET",])
def gues() :
    global mistery,lives
    if request.method == "POST":
        now = int(request.form.get("guess"))
        used.append(now)
        if lives == 1 :
            used.clear()
            mistery=random.randint(1,100)
            lives=11
            return render_template("gues.html", guesa="You ran out of tryies :(", lives=lives)
        elif now < mistery:
            lives -= 1
            return render_template("gues.html", guesa="bigger", used=used, lives=lives)
            
        elif now > mistery:
            lives -= 1
            return render_template("gues.html", guesa="smaller", used=used, lives=lives)
        
            

        else:
            used.clear()
            mistery=random.randint(1,100)
            return render_template("gues.html", guesa="You win !!!", lives=lives)
    else:
        return render_template("gues.html", active="gues" , guesa="First gues",lives=lives)
    


if __name__ == "__main__":
    app.run(debug=True)