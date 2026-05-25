import numpy as np
import pandas as pd
import seaborn as sb
import matplotlib.pyplot as plt
import plotly.offline as py
import plotly.graph_objs as go
import seaborn as sns
import warnings
warnings.filterwarnings('always')
warnings.filterwarnings('ignore')
import nltk
nltk.download('punkt')
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.metrics.pairwise import linear_kernel
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.feature_extraction.text import TfidfVectorizer
import flask
from flask import Flask, redirect, render_template, request, url_for
import pickle
import os

app = Flask(__name__)

# Define tfidf_matrix globally
tfidf_matrix = None

# Load the updated dataset
script_dir = os.path.dirname(__file__)
csv_path = os.path.join(script_dir, 'restaurant1_fixed.csv')
zomato_df = pd.read_csv(csv_path)

def get_recommendations(restaurant_name, sort_by='rating'):
    # Strip whitespace and convert to lowercase for more robust matching
    restaurant_name_clean = restaurant_name.strip()
    
    # Find the details of the input restaurant (case-insensitive and whitespace-insensitive)
    matching_restaurants = zomato_df[zomato_df['name'].str.strip() == restaurant_name_clean]
    
    # Check if restaurant exists
    if matching_restaurants.empty:
        return f"Error: Restaurant '{restaurant_name}' not found in the database. Please check the spelling and try again."
    
    input_restaurant = matching_restaurants.iloc[0]

    # Get the first keyword of the cuisine of the input restaurant
    first_cuisine_keyword = input_restaurant['cuisines'].split()[0]

    # Filter restaurants with cuisines that start with the first keyword
    similar_restaurants = zomato_df[zomato_df['cuisines'].apply(lambda x: x.split()[0] == first_cuisine_keyword)]

    # Remove duplicates while preserving order
    similar_restaurants = similar_restaurants[~similar_restaurants.duplicated(subset=['name', 'cuisines', 'cost'], keep='first')]
    
    # Sort based on the selected method
    if sort_by == 'cost':
        top_restaurants = similar_restaurants.sort_values(by='cost', ascending=True)
    else:  # default to rating
        top_restaurants = similar_restaurants.sort_values(by='Rating', ascending=True)
    
    return top_restaurants.head(10)


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/recommend', methods=['GET'])
def recommend():
    return render_template('recommend.html')

@app.route('/api/restaurants')
def get_restaurants():
    # Get all restaurant names from the database
    restaurant_names = zomato_df['name'].tolist()
    return {'restaurants': restaurant_names}

@app.route('/result', methods=['GET', 'POST'])
def result():
    if request.method == 'POST':
        restaurant_name = request.form.get('restaurant_name')
        sort_by = 'rating'  # default sort
        if not restaurant_name:
            return "Error: No restaurant name provided. Please go back and enter a restaurant name."
        top_restaurants = get_recommendations(restaurant_name, sort_by)
        if isinstance(top_restaurants, str):
            # If top_restaurants is a string, it's an error message
            return top_restaurants
        top_restaurants_list = top_restaurants.to_dict('records')
        return render_template('result.html', recommended_restaurants=top_restaurants_list, 
                             restaurant_name=restaurant_name, sort_by=sort_by)
    elif request.method == 'GET':
        restaurant_name = request.args.get('restaurant_name')
        sort_by = request.args.get('sort_by', 'rating')
        if not restaurant_name:
            return redirect(url_for('home'))
        top_restaurants = get_recommendations(restaurant_name, sort_by)
        if isinstance(top_restaurants, str):
            # If top_restaurants is a string, it's an error message
            return top_restaurants
        top_restaurants_list = top_restaurants.to_dict('records')
        return render_template('result.html', recommended_restaurants=top_restaurants_list, 
                             restaurant_name=restaurant_name, sort_by=sort_by)
    else:
        return redirect(url_for('home'))
if __name__ == '__main__':
    app.run(debug=True)




