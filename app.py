from flask import Flask,render_template,request
import pickle

popular_df=pickle.load(open('popular.pkl','rb'))
final_books=pickle.load(open('final_books.pkl','rb'))
similarity_score=pickle.load(open('cos_sim_df.pkl','rb'))

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/popular")
def popular():
    popular_dct = {'Book-Title':list(popular_df['Book-Title'].values),
                   'Votes':list(popular_df['num_ratings'].values),
                   'Rating':list(popular_df['rating'].values),
                   'Image-URL':list(popular_df['Image-URL-M'].values),
                   'Author':list(popular_df['Book-Author'].values)}
    return render_template("popular.html",data=popular_dct)

@app.route("/similarity",methods=['GET','POST'])
def similarity():
    if request.method=='POST':
        book_name=request.form['book_name']
        if book_name not in list(final_books['Book-Title'].values):
            return render_template("similarity.html",data="Not Found")
        else:
            dct={"Book-Title":[],"Book-Author":[],"Image-URL-M":[]}
            for i in similarity_score.loc[book_name].sort_values(ascending=False).head(6).index.values[1:]:
                dct['Book-Author'].append(final_books[final_books['Book-Title'] == i]['Book-Author'].unique()[0])
                dct['Image-URL-M'].append(final_books[final_books['Book-Title'] == i]['Image-URL-M'].unique()[0])
                dct['Book-Title'].append(i)
            print(dct)
            print(f"the name of the book is {book_name}")
            return render_template("similarity.html",data=dct)
    return render_template("similarity.html")

if __name__=='__main__':
    app.run(debug=True)
