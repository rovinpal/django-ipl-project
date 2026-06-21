# Django IPL Data Analysis Project

## Overview

This project analyzes IPL (Indian Premier League) data using Django ORM and visualizes the results using HighCharts.

The application imports IPL match and delivery data from CSV files into a relational database and exposes REST-style JSON endpoints that are consumed by chart pages.

---

## Features

### Data Import

* Custom Django management command for importing IPL data
* Uses Django ORM models
* Uses Foreign Key relationships between matches and deliveries
* Uses atomic database transactions to ensure data consistency

### API Endpoints

1. Number of matches played per year
2. Number of matches won per team per year
3. Extra runs conceded per team in 2016
4. Top 10 economical bowlers in 2015

### Data Visualization

HighCharts is used to render charts for all four analyses.

---

## Project Structure

```text
django-ipl-project/

├── manage.py
├── matches.csv
├── deliveries.csv
│
├── ipl_project/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── ipl/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   │
│   ├── management/
│   │   └── commands/
│   │       └── import_ipl.py
│   │
│   └── templates/
│       └── ipl/
│           ├── matches_per_year.html
│           ├── matches_won_per_team.html
│           ├── extra_runs_2016.html
│           └── economical_bowlers_2015.html
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd django-ipl-project
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Linux / macOS:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install django
```

---

## Database Setup

Run migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## Import IPL Dataset

Place the following files in the project root:

* matches.csv
* deliveries.csv

Run:

```bash
python manage.py import_ipl
```

---

## Running the Application

```bash
python manage.py runserver
```

Server:

```text
http://127.0.0.1:8000/
```

---

## API Endpoints

### Matches Per Year

```text
/api/matches-per-year/
```

### Matches Won Per Team Per Year

```text
/api/matches-won-per-team/
```

### Extra Runs Conceded in 2016

```text
/api/extra-runs-2016/
```

### Top 10 Economical Bowlers in 2015

```text
/api/economical-bowlers-2015/
```

---

## Chart Pages

### Matches Per Year

```text
/api/charts/matches-per-year/
```

### Matches Won Per Team Per Year

```text
/api/charts/matches-won-per-team/
```

### Extra Runs Conceded in 2016

```text
/api/charts/extra-runs-2016/
```

### Top 10 Economical Bowlers in 2015

```text
/api/charts/economical-bowlers-2015/
```

---

## Technologies Used

* Python
* Django
* Django ORM
* SQLite
* HighCharts
* HTML
* JavaScript

---

## Concepts Demonstrated

* Django MVC Architecture
* Django ORM Queries
* Aggregations (Count, Sum)
* Foreign Key Relationships
* Database Transactions
* Custom Management Commands
* JSON APIs
* Template Rendering
* Data Visualization
