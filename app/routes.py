from flask import Blueprint, render_template, send_file
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

main = Blueprint('main', __name__)

# Load dataset
DATA_PATH = os.path.join('data', 'netflix_viewing_trends.csv')
df = pd.read_csv(DATA_PATH)

@main.route('/')
def home():
    return render_template('home.html')

@main.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@main.route('/index')
def index():
    return render_template('index.html')

@main.route('/generate_pie_chart')
def generate_pie_chart():
    genre_counts = df['Genre'].value_counts()
    plt.figure(figsize=(8,8))
    plt.pie(genre_counts, labels=genre_counts.index, autopct='%1.1f%%', startangle=140)
    plt.title('Genre Distribution (Pie Chart)')

    # Ensure folder exists
    images_folder = os.path.join('static', 'images')
    if not os.path.exists(images_folder):
        os.makedirs(images_folder)

    graph_path = os.path.join(images_folder, 'pie_chart.png')
    plt.savefig(graph_path)
    plt.close()

    return send_file(graph_path, mimetype='image/png')


@main.route('/generate_bar_graph')
def generate_bar_graph():
    country_counts = df['Country'].value_counts().head(10)
    plt.figure(figsize=(10,6))
    sns.barplot(x=country_counts.index, y=country_counts.values)
    plt.xticks(rotation=45)
    plt.title('Top 10 Countries by Viewing Count (Bar Graph)')
    plt.xlabel('Country')
    plt.ylabel('Views')
    graph_path = os.path.join('static', 'images', 'bar_graph.png')
    plt.savefig(graph_path)
    plt.close()
    return send_file(graph_path, mimetype='image/png')

@main.route('/generate_line_chart')
def generate_line_chart():
    df['Watch_Date'] = pd.to_datetime(df['Watch_Date'])
    views_per_month = df.groupby(df['Watch_Date'].dt.to_period('M')).size()
    plt.figure(figsize=(12,6))
    views_per_month.plot()
    plt.title('Monthly Views Over Time (Line Chart)')
    plt.xlabel('Month')
    plt.ylabel('Number of Views')
    plt.grid(True)
    graph_path = os.path.join('static', 'images', 'line_chart.png')
    plt.savefig(graph_path)
    plt.close()
    return send_file(graph_path, mimetype='image/png')
@main.route('/generate_pie_chart')
def generate_pie_chart():
    # generate pie chart and send file
    ...

@main.route('/generate_bar_graph')
def generate_bar_graph():
    # generate bar graph and send file
    ...

@main.route('/generate_line_chart')
def generate_line_chart():
    # generate line chart and send file
    ...
