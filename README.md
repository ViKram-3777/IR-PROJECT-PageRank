# PageRank Blogger Ranking System

![tests](https://github.com/ViKram-3777/IR-PROJECT-PageRank/actions/workflows/tests.yml/badge.svg)

An Information Retrieval course project: a Flask web app that ranks a network of
blogs by link influence using the PageRank algorithm, implemented from scratch
(no graph libraries).

You can add or remove blogs, choose who links to whom, change the damping factor,
and recompute the ranking.

## What it does

- **Ranks blogs with PageRank**, using power iteration until the ranks stop changing.
- **Handles dangling blogs** (blogs with no outgoing links) correctly, so the ranks always add up to 1.
- **Edits the link graph** from the browser: add or remove blogs and toggle links between them.
- **Adjustable damping factor** (0–1, default 0.85).
- **Validates input**: bad IDs, self-links and out-of-range damping factors get a clear 400/404 error instead of a crash.
- **Stores data in a JSON file**, written atomically so a crash cannot corrupt it.

## The algorithm

For a network of N blogs and damping factor d:

```
PR(A) = (1 - d) / N  +  d × ( Σ PR(T) / C(T)  +  Σ PR(D) / N )
                             T links to A        D is dangling
```

- `C(T)` is the number of distinct blogs that T links to.
- A **dangling** blog links to nobody. Its rank is spread evenly across all blogs (the "random jump"). Without this, rank leaks out of the network and the scores no longer add up to 1.
- Self-links, duplicate links and links to deleted blogs are ignored.
- Iteration stops when the total change between rounds is below `1e-8` (at most 100 rounds).

The code is `calculate_pagerank()` in [app.py](app.py). The tests in
[tests/test_pagerank.py](tests/test_pagerank.py) check it against values worked out by hand.

### Result on the sample network

The app starts with 30 tech blogs and 144 links. With d = 0.85:

| Rank | Blog | PageRank | Incoming links |
|---|---|---|---|
| 1 | The Verge | 4.84% | 7 |
| 2 | TechRadar | 4.29% | 6 |
| 3 | TechCrunch | 4.19% | 6 |
| 4 | Codrops | 4.11% | 6 |
| 5 | VentureBeat | 3.89% | 6 |

TechRadar, TechCrunch, Codrops and VentureBeat all have 6 incoming links but different
scores. PageRank counts *who* links to you, not just *how many*.

## Run it

Requires Python 3.10 or later.

```bash
git clone https://github.com/ViKram-3777/IR-PROJECT-PageRank.git
cd IR-PROJECT-PageRank
python -m venv venv
venv\Scripts\activate          # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://localhost:5000.

The first run creates `bloggers_data.json` from the sample network in `app.py`.
Delete that file to start over.

Optional settings:

| Variable | Default | Purpose |
|---|---|---|
| `PORT` | `5000` | Port to run on |
| `FLASK_DEBUG` | off | Set to `1` for debug mode (local development only) |
| `PAGERANK_DATA_FILE` | `bloggers_data.json` | Where to store the data |

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

20 tests cover the algorithm (hand-computed values, dangling blogs, ranks summing to 1,
ignored bad links) and the routes (adding, removing, linking, input validation).
GitHub Actions runs them on every push.

## Routes

| Method | Path | Purpose |
|---|---|---|
| GET | `/` | Rankings and network stats |
| GET | `/blogger/<id>` | Manage one blog's links |
| POST | `/add_blogger` | Add a blog (`name`, `url`, `category`) |
| POST | `/remove_blogger/<id>` | Remove a blog and every link to it |
| POST | `/toggle_link` | Add or remove a link (`from_id`, `to_id`) |
| POST | `/calculate_pagerank` | Recompute ranks (`damping_factor`) |
| POST | `/reset_pagerank` | Reset all ranks to 1/N |

## Project structure

```
app.py                  Flask app, sample data and the PageRank implementation
templates/
  index.html            Rankings page
  blogger_details.html  Link management page
tests/
  test_pagerank.py      Algorithm tests
  test_routes.py        Route tests
.github/workflows/      CI: runs pytest on every push
```

## Limitations

- A single JSON file is used as storage, so it is meant for one user at a time.
- The links between the sample blogs are made up for demonstration. They are not scraped from the real sites.
- The pages have no login or CSRF protection, so run it locally only.

## License

MIT. See [LICENSE](LICENSE).
