<h1 align="center">Goldilocks Zone</h1>

A Django web application for exploring and filtering confirmed exoplanets using data from the **NASA Exoplanet Archive**.

Built as a hands-on project to practice relational database modeling, external API ingestion, automated testing (with mocked network calls), and cloud deployment, all while I learn about astronomy.

> **Status:** early development. See the [Roadmap](#️-roadmap) for current progress.

---

## Planned Features

- **NASA TAP Integration:** Custom Django management command (`import_exoplanets`) to fetch and sync planetary data from the `pscomppars` table.
- **Relational Data Model:** Separates host stars (`Star`) and orbiting worlds (`Planet`) to avoid data duplication and enable star-system queries.
- **Catalog & Filtering:** Browse exoplanets and filter by physical traits, discovery method, or location in the habitable zone (the *Goldilocks Zone*).
- **Detailed Views:** Individual pages displaying orbital parameters, equilibrium temperature, radius, mass, and host star characteristics.
- **User Space:** Authentication system allowing users to bookmark favorite worlds or keep an observation journal.

> **Note:** being in the habitable zone does not mean a planet is habitable. It only means the energy it receives from its star falls within a promising range.

---

## Tech Stack

- **Backend:** Python, Django
- **Database:** SQLite for local initial setup, PostgreSQL (Neon) for production
- **Data Source:** [NASA Exoplanet Archive TAP Service](https://exoplanetarchive.ipac.caltech.edu/docs/TAP/usingTAP.html) (`pscomppars` table)
- **Testing:** Django `TestCase` with `unittest.mock`
- **Hosting *(planned)*:** Render + Neon

---

## Data Architecture

The database normalizes NASA's flat `pscomppars` table into two core models:

* **`Star`:** Stores host star attributes (`hostname`, spectral type, effective temperature, mass, radius, distance from Earth).
* **`Planet`:** Linked to `Star` via a `ForeignKey` (`1:N`). Stores planetary metrics (`pl_name`, discovery year/method, orbital period, semi-major axis, mass, radius, equilibrium temperature, insolation flux).

---

## Local Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/algaerithm/goldilocks-zone.git
   cd goldilocks-zone
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply database migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Import exoplanet data from NASA** *(command not implemented yet)*:
   ```bash
   python manage.py import_exoplanets
   ```

6. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

---

## Running Tests

Automated tests will verify the data ingestion pipeline, model constraints, and views without making live requests to NASA's servers:

```bash
python manage.py test
```

---

## Roadmap

- [x] Project concept & architecture design
- [ ] Model `Star` and `Planet` entities
- [ ] Build `import_exoplanets` management command + mocked unit tests
- [ ] Implement catalog listing, search filters, and detail pages
- [ ] Deploy to Render + Neon PostgreSQL
- [ ] Add user authentication for favorites and observation logs
