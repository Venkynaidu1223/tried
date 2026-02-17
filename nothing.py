from flask import Flask,request,jsonify
app=Flask(__name__)
d={1:'a',2:'b',3:'c'}
@app.route("/")
def sam():
    return jsonify(d)
@app.route("/<int:num>")
def samed(num):
    if num in d:
        return jsonify({'data':d.get(num)}),200
    else:
        return jsonify({'error':'not present'})
@app.route("/post",methods=["POST"])
def sams():
    x=request.get_json(silent=True) or {}
    e=x.get('num')
    if e in d:
        return jsonify({"already exits":201})
    d[e]=x.get('name')
    return jsonify({'created':201})
if(__name__=="__main__"):
    app.run(debug=True,port=7000)