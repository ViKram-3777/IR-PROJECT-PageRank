# requirements.txt
Flask==3.0.0
Werkzeug==3.0.1

# ========================================
# README.md
# ========================================

# PageRank Blogger Ranking System

A Flask-based web application that implements Google's PageRank algorithm to rank bloggers based on their link network influence.

## Features

- **Add/Remove Bloggers**: Manage your blogger database with name, URL, and category
- **Link Management**: Define relationships between bloggers (who links to whom)
- **PageRank Calculation**: Calculate influence scores using the PageRank algorithm
- **Adjustable Damping Factor**: Customize the algorithm parameters (default: 0.85)
- **Network Statistics**: View total bloggers, links, and average connections
- **Beautiful UI**: Modern, responsive design with gradient backgrounds
- **Persistent Storage**: Data saved in JSON format

## Project Structure

```
blogger-pagerank/
│
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── bloggers_data.json         # Data storage (auto-created)
│
└── templates/
    ├── index.html             # Main page with rankings
    └── blogger_details.html   # Link management page
```

## Installation

1. **Clone or create the project directory**:
```bash
mkdir blogger-pagerank
cd blogger-pagerank
```

2. **Create the files**:
   - Copy `app.py` content
   - Create `templates` folder
   - Copy `index.html` into `templates/`
   - Copy `blogger_details.html` into `templates/`
   - Create `requirements.txt`

3. **Set up virtual environment** (recommended):
```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

4. **Install dependencies**:
```bash
pip install -r requirements.txt
```

## Running the Application

1. **Start the Flask server**:
```bash
python app.py
```

2. **Open your browser** and navigate to:
```
http://localhost:5000
```

## Usage Guide

### Adding Bloggers

1. Use the "Add New Blogger" form on the left sidebar
2. Enter blogger name, website URL, and category
3. Click "Add Blogger"

### Managing Links

1. Click "Manage Links" button next to any blogger
2. Click on blogger names to toggle outgoing links
3. View incoming links in the right panel
4. Links update in real-time

### Calculating PageRank

1. Adjust the damping factor slider (optional)
2. Click "Calculate PageRank" button
3. Rankings will update based on link network
4. Higher PageRank = more influential

### Understanding Results

- **Rank 1-3**: Medal-colored badges (gold, silver, bronze)
- **PageRank Score**: Shown as percentage (higher is better)
- **Outgoing Links**: Number of blogs this blogger links to
- **Incoming Links**: Number of blogs linking to this blogger

## PageRank Algorithm

The system implements the classic PageRank formula:

```
PR(A) = (1-d)/N + d × Σ(PR(Ti)/C(Ti))
```

Where:
- `PR(A)` = PageRank of blogger A
- `d` = Damping factor (default 0.85)
- `N` = Total number of bloggers
- `PR(Ti)` = PageRank of blogger i linking to A
- `C(Ti)` = Number of outgoing links from blogger i

### Key Concepts

1. **Damping Factor**: Probability of following a link (vs. random jump)
2. **Link Quality**: Links from high-ranked bloggers count more
3. **Iteration**: Runs 30 iterations to converge to stable rankings
4. **Network Effect**: Your rank depends on who links to you

## API Endpoints

- `GET /` - Main page with rankings
- `POST /add_blogger` - Add new blogger
- `POST /remove_blogger/<id>` - Remove blogger
- `POST /toggle_link` - Toggle link between bloggers
- `POST /calculate_pagerank` - Calculate rankings
- `POST /reset_pagerank` - Reset all rankings
- `GET /blogger/<id>` - Link management page

## Data Storage

Data is stored in `bloggers_data.json` with the following structure:

```json
{
  "bloggers": [
    {
      "id": 1,
      "name": "Blogger Name",
      "url": "https://example.com",
      "category": "Technology",
      "links_to": [2, 3],
      "pagerank": 0.25
    }
  ]
}
```

## Customization

### Change Port
Edit `app.py` line:
```python
app.run(debug=True, port=5000)  # Change 5000 to your port
```

### Modify Default Bloggers
Edit the `initial_data` dictionary in `app.py`

### Adjust Iterations
Edit the `iterations` parameter in `calculate_pagerank()` function (default: 30)

### Styling
Edit the `<style>` section in template files to customize appearance

## Use Cases

1. **Blogger Network Analysis**: Understand influence in your niche
2. **Link Building Strategy**: Identify high-value linking opportunities
3. **Content Partnership**: Find influential bloggers to collaborate with
4. **SEO Research**: Analyze link equity distribution
5. **Educational**: Learn how PageRank algorithm works

## Future Enhancements

- [ ] Web scraping to auto-detect links
- [ ] RSS feed integration
- [ ] Export rankings to CSV/PDF
- [ ] Network visualization with graphs
- [ ] Historical PageRank tracking
- [ ] Multi-user support with authentication
- [ ] REST API for external integrations
- [ ] Batch import/export functionality

## Troubleshooting

**Port already in use**:
```bash
# Change port in app.py or kill existing process
```

**Module not found**:
```bash
pip install -r requirements.txt
```

**Data file corrupted**:
```bash
# Delete bloggers_data.json and restart app
rm bloggers_data.json
python app.py
```

## Technical Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Storage**: JSON file-based
- **Algorithm**: PageRank implementation

## License

MIT License - Feel free to use and modify for your projects

## Contributing

Contributions welcome! Feel free to submit issues and pull requests.

## Author

Created as an educational project to demonstrate PageRank algorithm implementation.

## Acknowledgments

- Google's original PageRank paper by Larry Page and Sergey Brin
- Flask documentation and community
- PageRank algorithm research and implementations