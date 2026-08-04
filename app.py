"""PageRank Blogger Ranking System: a Flask app that ranks blogs by link influence."""
import json
import os
import tempfile

from flask import Flask, render_template, request, jsonify, redirect, url_for

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Runtime data file. It is created from SEED_DATA on first run and is not
# tracked in git. Set PAGERANK_DATA_FILE to use a different location.
DATA_FILE = os.environ.get('PAGERANK_DATA_FILE', os.path.join(BASE_DIR, 'bloggers_data.json'))

# Starting network of 30 tech blogs used the first time the app runs.
SEED_DATA = {
    'bloggers': [
        {
            'id': 1,
            'name': 'TechCrunch',
            'url': 'https://techcrunch.com',
            'category': 'Tech News',
            'links_to': [2, 5, 8, 12, 15],
            'pagerank': 0.033
        },
        {
            'id': 2,
            'name': 'The Verge',
            'url': 'https://www.theverge.com',
            'category': 'Tech & Culture',
            'links_to': [1, 3, 7, 11, 18],
            'pagerank': 0.033
        },
        {
            'id': 3,
            'name': 'Ars Technica',
            'url': 'https://arstechnica.com',
            'category': 'Tech Analysis',
            'links_to': [1, 2, 4, 9, 14, 20],
            'pagerank': 0.033
        },
        {
            'id': 4,
            'name': 'Hacker News',
            'url': 'https://news.ycombinator.com',
            'category': 'Tech Community',
            'links_to': [2, 3, 6, 10, 16],
            'pagerank': 0.033
        },
        {
            'id': 5,
            'name': 'CSS-Tricks',
            'url': 'https://css-tricks.com',
            'category': 'Web Development',
            'links_to': [2, 4, 13, 17],
            'pagerank': 0.033
        },
        {
            'id': 6,
            'name': 'Smashing Magazine',
            'url': 'https://www.smashingmagazine.com',
            'category': 'Web Design',
            'links_to': [5, 13, 17, 21, 25],
            'pagerank': 0.033
        },
        {
            'id': 7,
            'name': 'Wired',
            'url': 'https://www.wired.com',
            'category': 'Technology & Science',
            'links_to': [1, 2, 8, 11, 19],
            'pagerank': 0.033
        },
        {
            'id': 8,
            'name': 'Engadget',
            'url': 'https://www.engadget.com',
            'category': 'Consumer Tech',
            'links_to': [1, 7, 9, 14, 22],
            'pagerank': 0.033
        },
        {
            'id': 9,
            'name': 'The Next Web',
            'url': 'https://thenextweb.com',
            'category': 'Tech News',
            'links_to': [3, 8, 12, 16, 23],
            'pagerank': 0.033
        },
        {
            'id': 10,
            'name': 'Dev.to',
            'url': 'https://dev.to',
            'category': 'Developer Community',
            'links_to': [4, 5, 13, 17, 24],
            'pagerank': 0.033
        },
        {
            'id': 11,
            'name': 'Mashable',
            'url': 'https://mashable.com',
            'category': 'Digital Culture',
            'links_to': [2, 7, 14, 18, 26],
            'pagerank': 0.033
        },
        {
            'id': 12,
            'name': 'VentureBeat',
            'url': 'https://venturebeat.com',
            'category': 'Tech Business',
            'links_to': [1, 9, 15, 20, 27],
            'pagerank': 0.033
        },
        {
            'id': 13,
            'name': 'A List Apart',
            'url': 'https://alistapart.com',
            'category': 'Web Standards',
            'links_to': [5, 6, 10, 17, 21],
            'pagerank': 0.033
        },
        {
            'id': 14,
            'name': 'CNET',
            'url': 'https://www.cnet.com',
            'category': 'Tech Reviews',
            'links_to': [3, 8, 11, 19, 28],
            'pagerank': 0.033
        },
        {
            'id': 15,
            'name': 'ReadWrite',
            'url': 'https://readwrite.com',
            'category': 'Emerging Tech',
            'links_to': [1, 12, 16, 23, 29],
            'pagerank': 0.033
        },
        {
            'id': 16,
            'name': 'SitePoint',
            'url': 'https://www.sitepoint.com',
            'category': 'Web Development',
            'links_to': [4, 9, 10, 15, 24],
            'pagerank': 0.033
        },
        {
            'id': 17,
            'name': 'Codrops',
            'url': 'https://tympanus.net/codrops',
            'category': 'Web Design & Dev',
            'links_to': [5, 6, 10, 13, 21],
            'pagerank': 0.033
        },
        {
            'id': 18,
            'name': 'TechRadar',
            'url': 'https://www.techradar.com',
            'category': 'Tech Reviews',
            'links_to': [2, 11, 19, 22, 30],
            'pagerank': 0.033
        },
        {
            'id': 19,
            'name': 'ZDNet',
            'url': 'https://www.zdnet.com',
            'category': 'Enterprise Tech',
            'links_to': [7, 14, 18, 26, 28],
            'pagerank': 0.033
        },
        {
            'id': 20,
            'name': 'TNW Conference',
            'url': 'https://thenextweb.com/conference',
            'category': 'Tech Events',
            'links_to': [3, 9, 12, 23, 27],
            'pagerank': 0.033
        },
        {
            'id': 21,
            'name': 'Web Designer Depot',
            'url': 'https://www.webdesignerdepot.com',
            'category': 'Web Design',
            'links_to': [6, 13, 17, 25, 29],
            'pagerank': 0.033
        },
        {
            'id': 22,
            'name': 'Android Authority',
            'url': 'https://www.androidauthority.com',
            'category': 'Mobile Tech',
            'links_to': [8, 18, 28, 30],
            'pagerank': 0.033
        },
        {
            'id': 23,
            'name': 'Product Hunt Blog',
            'url': 'https://www.producthunt.com/stories',
            'category': 'Startups & Products',
            'links_to': [9, 12, 15, 20, 27],
            'pagerank': 0.033
        },
        {
            'id': 24,
            'name': 'freeCodeCamp',
            'url': 'https://www.freecodecamp.org/news',
            'category': 'Coding Education',
            'links_to': [10, 16, 25, 29],
            'pagerank': 0.033
        },
        {
            'id': 25,
            'name': 'Design Shack',
            'url': 'https://designshack.net',
            'category': 'Design Resources',
            'links_to': [6, 17, 21, 24],
            'pagerank': 0.033
        },
        {
            'id': 26,
            'name': 'Digital Trends',
            'url': 'https://www.digitaltrends.com',
            'category': 'Tech & Lifestyle',
            'links_to': [11, 18, 19, 28, 30],
            'pagerank': 0.033
        },
        {
            'id': 27,
            'name': 'TechSpot',
            'url': 'https://www.techspot.com',
            'category': 'PC Hardware',
            'links_to': [12, 20, 23, 28],
            'pagerank': 0.033
        },
        {
            'id': 28,
            'name': 'Tom\'s Hardware',
            'url': 'https://www.tomshardware.com',
            'category': 'Hardware Reviews',
            'links_to': [14, 19, 22, 26, 27],
            'pagerank': 0.033
        },
        {
            'id': 29,
            'name': 'Hackernoon',
            'url': 'https://hackernoon.com',
            'category': 'Tech Stories',
            'links_to': [15, 21, 24, 30],
            'pagerank': 0.033
        },
        {
            'id': 30,
            'name': 'MIT Technology Review',
            'url': 'https://www.technologyreview.com',
            'category': 'Tech Research',
            'links_to': [18, 22, 26, 29],
            'pagerank': 0.033
        }
    ]

    }


def ensure_data_file():
    """Create the data file from SEED_DATA if it does not exist yet."""
    if not os.path.exists(DATA_FILE):
        save_data(json.loads(json.dumps(SEED_DATA)))  # deep copy


def load_data():
    """Load blogger data from the JSON file."""
    ensure_data_file()
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_data(data):
    """Save blogger data atomically, so a crash mid-write cannot corrupt the file."""
    directory = os.path.dirname(DATA_FILE) or '.'
    fd, tmp_path = tempfile.mkstemp(dir=directory, suffix='.tmp')
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
        os.replace(tmp_path, DATA_FILE)
    except BaseException:
        os.remove(tmp_path)
        raise


def calculate_pagerank(bloggers, damping_factor=0.85, max_iterations=100, tolerance=1e-8):
    """Calculate PageRank for all bloggers using power iteration.

    PR(A) = (1 - d) / N + d * (sum of PR(T) / C(T) for every T linking to A
                               + sum of PR(D) / N for every dangling D)

    A "dangling" blogger has no outgoing links. Its rank is spread evenly
    over everyone, so the total rank always stays 1.0 instead of leaking away.
    Links to unknown ids and self-links are ignored. Iteration stops when the
    total change between rounds drops below `tolerance`.
    """
    n = len(bloggers)
    if n == 0:
        return bloggers

    ids = {b['id'] for b in bloggers}
    # Clean outgoing links once: known targets only, no self-links, no duplicates.
    out_links = {
        b['id']: sorted({t for t in b['links_to'] if t in ids and t != b['id']})
        for b in bloggers
    }
    incoming = {i: [] for i in ids}
    for source, targets in out_links.items():
        for target in targets:
            incoming[target].append(source)

    ranks = {i: 1.0 / n for i in ids}
    for _ in range(max_iterations):
        dangling_sum = sum(ranks[i] for i in ids if not out_links[i])
        base = (1 - damping_factor) / n + damping_factor * dangling_sum / n
        new_ranks = {
            i: base + damping_factor * sum(ranks[s] / len(out_links[s]) for s in incoming[i])
            for i in ids
        }
        delta = sum(abs(new_ranks[i] - ranks[i]) for i in ids)
        ranks = new_ranks
        if delta < tolerance:
            break

    for blogger in bloggers:
        blogger['pagerank'] = ranks[blogger['id']]

    # Highest rank first; ties broken by id so the order is stable.
    bloggers.sort(key=lambda x: (-x['pagerank'], x['id']))
    return bloggers

def get_incoming_links(blogger_id, bloggers):
    """Get list of bloggers linking to this blogger"""
    return [b for b in bloggers if blogger_id in b['links_to']]


@app.route('/')
def index():
    """Main page"""
    data = load_data()
    bloggers = data['bloggers']
    
    # Calculate statistics
    total_links = sum(len(b['links_to']) for b in bloggers)
    avg_links = total_links / len(bloggers) if bloggers else 0
    
    stats = {
        'total_bloggers': len(bloggers),
        'total_links': total_links,
        'avg_links': round(avg_links, 1)
    }
    
    return render_template('index.html', bloggers=bloggers, stats=stats)

@app.route('/add_blogger', methods=['POST'])
def add_blogger():
    """Add a new blogger"""
    data = load_data()
    bloggers = data['bloggers']
    
    name = request.form.get('name')
    url = request.form.get('url')
    category = request.form.get('category', 'General')
    
    if not name or not url:
        return jsonify({'error': 'Name and URL are required'}), 400
    
    # Get new ID
    new_id = max([b['id'] for b in bloggers], default=0) + 1
    
    new_blogger = {
        'id': new_id,
        'name': name,
        'url': url,
        'category': category,
        'links_to': [],
        'pagerank': 1.0 / (len(bloggers) + 1)
    }
    
    bloggers.append(new_blogger)
    save_data(data)
    
    return redirect(url_for('index'))

@app.route('/remove_blogger/<int:blogger_id>', methods=['POST'])
def remove_blogger(blogger_id):
    """Remove a blogger"""
    data = load_data()
    bloggers = data['bloggers']
    
    # Remove blogger
    bloggers = [b for b in bloggers if b['id'] != blogger_id]
    
    # Remove references to this blogger in links
    for blogger in bloggers:
        blogger['links_to'] = [lid for lid in blogger['links_to'] if lid != blogger_id]
    
    data['bloggers'] = bloggers
    save_data(data)
    
    return redirect(url_for('index'))

@app.route('/toggle_link', methods=['POST'])
def toggle_link():
    """Toggle a link between two bloggers"""
    try:
        from_id = int(request.form.get('from_id', ''))
        to_id = int(request.form.get('to_id', ''))
    except ValueError:
        return jsonify({'error': 'from_id and to_id must be integers'}), 400
    if from_id == to_id:
        return jsonify({'error': 'A blogger cannot link to itself'}), 400

    data = load_data()
    bloggers = data['bloggers']
    ids = {b['id'] for b in bloggers}
    if from_id not in ids or to_id not in ids:
        return jsonify({'error': 'Blogger not found'}), 404

    # Find the blogger
    for blogger in bloggers:
        if blogger['id'] == from_id:
            if to_id in blogger['links_to']:
                blogger['links_to'].remove(to_id)
            else:
                blogger['links_to'].append(to_id)
            break
    
    save_data(data)
    return jsonify({'success': True})

@app.route('/calculate_pagerank', methods=['POST'])
def calc_pagerank():
    """Calculate PageRank for all bloggers"""
    try:
        damping_factor = float(request.form.get('damping_factor', 0.85))
    except ValueError:
        return jsonify({'error': 'damping_factor must be a number'}), 400
    if not 0 < damping_factor < 1:
        return jsonify({'error': 'damping_factor must be between 0 and 1'}), 400

    data = load_data()
    bloggers = data['bloggers']
    
    bloggers = calculate_pagerank(bloggers, damping_factor)
    data['bloggers'] = bloggers
    save_data(data)
    
    return redirect(url_for('index'))

@app.route('/reset_pagerank', methods=['POST'])
def reset_pagerank():
    """Reset all PageRank values"""
    data = load_data()
    bloggers = data['bloggers']
    
    n = len(bloggers)
    for blogger in bloggers:
        blogger['pagerank'] = 1.0 / n if n > 0 else 0
    
    save_data(data)
    return redirect(url_for('index'))

@app.route('/blogger/<int:blogger_id>')
def blogger_details(blogger_id):
    """Show details for a specific blogger"""
    data = load_data()
    bloggers = data['bloggers']
    
    blogger = next((b for b in bloggers if b['id'] == blogger_id), None)
    if not blogger:
        return "Blogger not found", 404
    
    incoming = get_incoming_links(blogger_id, bloggers)
    outgoing = [b for b in bloggers if b['id'] in blogger['links_to']]
    
    return render_template('blogger_details.html', 
                         blogger=blogger, 
                         incoming=incoming, 
                         outgoing=outgoing,
                         all_bloggers=bloggers)

if __name__ == '__main__':
    # Debug mode is off unless FLASK_DEBUG=1 is set.
    app.run(debug=os.environ.get('FLASK_DEBUG') == '1',
            port=int(os.environ.get('PORT', 5000)))