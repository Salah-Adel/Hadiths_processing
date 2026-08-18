from flask import Flask , request , jsonify
from flasgger import Swagger
from semantic_search import Search
from data_preprocessing import DataPreprocessor
from utilz import load_and_preprocess_data

print ("Loading and preprocessing Data ....")
df = load_and_preprocess_data('D:\progect_instant\Hadeths_Project\Hadeths - Hadeths.csv')

print ("Initializing Semantic Search Data ...")
preprocessor = DataPreprocessor()
searcher = Search (df , preprocessor = preprocessor )

app = Flask(__name__)
swagger = Swagger(app)

@app.route('/' , methods = ['GET'])
def home():
    return jsonify({
        "Message":"Hadethe API is RUNNING..",
        "swagger":"/apidocs",
        "search_example":"/search?search=الصلاه"
    })
    
@app.route('/search',methods = ['GET'])
def search():
    """
    Search Hadithes
    ----
    tags:
        - Search
    parameters:
        - name : search
          in : query
          type : string
          required : true
          description : Search query
          example : الصلاة
    responses :
        200 :
            description : Sucessful Search 
        400 : 
            description : Missing Parameter
            
    """
    user_query = request.args.get('search')
    if not user_query:
        return jsonify ({'error':'Missing Parameter'}),400
    results = searcher.find_similar_conversations(
        user_query,
        threshold = 0.6,
        top_n = 10
    )
    return jsonify ({
        'original':user_query,
        'processed':results
    })
    
@app.route('/clean', methods=['GET'])
def clean():
    """
    claen Hadiths
    ---
    tags:
      - claen
    parameters:
      - name: text
        in: query
        type: string
        required: true
        description: Search query
        example: الصلاة
    responses:
      200:
        description: Successful search
      400:
        description: Missing parameter
    """
    pass



if __name__ == "__main__":
    app.run(host = '0.0.0.0' , port = 5000 , debug = True)