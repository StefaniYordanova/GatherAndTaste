# Gather&Taste

**[🌐 View Live Application](http://16.192.73.28/)**

**Discover recipes. Share your creations.**

Gather&Taste is a Django web application designed for people who enjoy discovering, creating, and sharing recipes. It provides an organized space where users can manage their own recipes, explore culinary ideas shared by others, and connect with people who share their passion for cooking.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [How It Works](#how-it-works)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Running Tests](#running-tests)
- [Usage](#usage)
- [Author](#author)

## Overview

The idea behind the project is to combine recipe management with social functionality, allowing users not only to organize their own culinary creations but also to interact with other members of the community.

Each user can create and manage recipes, organize ingredients and preparation instructions, save favourite dishes, and leave reviews.

The application also provides social features that make discovering new recipes more interactive, while allowing users to maintain control over the visibility of their own content.

## Features

### Recipe Management

- Create, view, edit, and delete personal recipes.
- Add detailed recipe descriptions and images.
- Organize ingredients and preparation steps separately.
- Manage ingredients and instructions dynamically when creating or editing recipes.
- Choose whether a recipe should be publicly available or private.
- Manage your own recipes from your profile.

### Recipe Discovery

- Explore publicly available recipes shared by other users.
- Browse individual recipe detail pages.
- Discover new cooking ideas and culinary inspiration.
- Search for recipes using the available search functionality.

### User Accounts and Profiles

- Register and authenticate using your email or phone number.
- Manage personal account information.
- View individual user profiles.
- Explore recipes created by other users.
- Follow and unfollow other members of the community.
- View relevant user statistics.

### Reviews and Ratings

- Leave reviews on recipes.
- Share personal opinions and cooking experiences.
- Rate recipes and help other users discover interesting dishes.
- Manage your own reviews.

### Collections

- Save recipes you enjoy to your personal collections.
- Keep interesting recipes organized in one place.
- Easily revisit previously saved recipes.
- Manage your saved recipes.


## How It Works

**1. Create your account and profile**

Register with your details and automatically get a linked profile ready to customize with your bio, name, and avatar.

**2. Explore and share recipes**

Publish recipes, control visibility, and browse public creations from across the community.

**3. Follow cooks you love**

Follow other users to keep track of their public recipes and profile activity without cluttering your own profile.

**4. Leave reviews and engage**

Share thoughts and reviews on dishes and interact with other members of the community.

## Tech Stack

Gather & Taste is built using the following technologies:

- **Python** — application logic and backend development.
- **Django** — web framework.
- **HTML5** — page structure and Django templates.
- **CSS3** — styling and visual layout.
- **PostgreSQL** — relational database management and data storage.
- **Git and GitHub** — version control and source code management.

## Project Structure

Gather & Taste is structured into modular Django apps, project configuration, and a dedicated test layout.

- **`accounts/`** — Handles user authentication, account management, and profile functionality.
- **`api/`** — Provides API endpoints for platform and activity statistics.
- **`common/`** — Home page and shared application utilities.
- **`follows/`** — `Follow` model and social following relationships (`following` / `followers`).
- **`GatherAndTaste/`** — Main Django project package (`settings.py`, `urls.py`, `wsgi.py`, `asgi.py`).
- **`recipes/`** — `Recipe` models, visibility choices, and recipe-related functionality.
- **`reviews/`** — `Review` models, forms, and views for rating and commenting on recipes.
- **`tests/`** — Test suite organized by app and layer (validators, models, forms, and views).
- **`media/`** — User-uploaded media files (such as profile images).
- **`static/`** — Static assets, including stylesheets and images.
- **`templates/`** — HTML templates for accounts, profiles, recipes, reviews, and common pages.

### Root Files

- **`manage.py`** — Django's command-line utility for running migrations, servers, and tests.
- **`requirements.txt`** — Lists Python dependencies required to run and test the project.
- **`.env.example`** — Template showing environment variables required for local setup.
- **`.gitignore`** — Specifies files and directories ignored by Git.

## Installation

Follow these steps to set up Gather & Taste locally.

### Prerequisites

Make sure you have the following installed:

- Python 3
- Git
- `pip` (Python package installer)

### 1. Clone the repository

```bash
git clone https://github.com/StefaniYordanova/GatherAndTaste.git
```

Navigate into the project directory:

```bash
cd GatherAndTaste
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it on macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root from `.env.example`:

```bash
cp .env.example .env
```

Update `.env` with your local configuration values as described in `.env.example`.

**Important:** Never commit your `.env` file to GitHub. Keep secrets local and use `.env.example` as a reference.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Running Tests

You can run the full test suite or target specific apps and test modules directly from the project root:

```bash
# Run all tests
python manage.py test

# Run tests for a specific app
python manage.py test tests.accounts
```

## Usage

### 1. Explore the Home Page

Start by exploring the home page and navigating through the application's main sections.

<img width="1317" height="777" alt="home1" src="https://github.com/user-attachments/assets/84a75efd-65bb-4a1a-8234-1e7b83a05237" />

### 2. Create an Account

Register for an account to access your personal profile and the application's authenticated features.

<img width="1327" height="781" alt="2" src="https://github.com/user-attachments/assets/253185ad-e23c-4a8e-b052-4272ebfca46f" />

<img width="1336" height="784" alt="3" src="https://github.com/user-attachments/assets/35a30517-0803-447c-8741-8a08fa990644" />

### 3. Create and Manage Recipes

Add your own recipes, provide the necessary information, upload images, and organize ingredients and preparation steps.

<img width="1324" height="781" alt="4" src="https://github.com/user-attachments/assets/995b365f-33f3-4536-9059-e57fd7de8581" />

<img width="1328" height="775" alt="5" src="https://github.com/user-attachments/assets/9fb8481f-4302-42ab-8143-6b27418b7f58" />

### 4. Discover Other Recipes

Browse publicly available recipes created by other members of the community and explore their details.

<img width="1328" height="777" alt="6" src="https://github.com/user-attachments/assets/5f34e6f0-e35d-44c9-8077-e0df4d2b8d1b" />

### 5. Manage Your Favorites

Save recipes to your Favorites collection to keep your preferred dishes organized.

<img width="1344" height="760" alt="7" src="https://github.com/user-attachments/assets/e8974507-f703-4c2c-ac84-bbdff6056ec4" />

### 6. Interact with the Community

Explore user profiles, follow other members, and share your opinions through recipe reviews and ratings.

<img width="1345" height="788" alt="Screenshot 2026-12-08 at 15 30 26" src="https://github.com/user-attachments/assets/cb83e6ac-01a4-4ba6-a398-f41e39e21825" />

<img width="1336" height="777" alt="Screenshot 2026-12-08 at 15 31 10" src="https://github.com/user-attachments/assets/2a59d8bc-cf59-41f1-9bc0-0d39d7c9bdd5" />

<img width="1327" height="673" alt="Screenshot 2026-12-08 at 15 38 57" src="https://github.com/user-attachments/assets/fbb86e97-de96-4d43-8c92-f01855d9e6d3" />

<img width="1343" height="631" alt="Screenshot 2026-12-08 at 15 40 30" src="https://github.com/user-attachments/assets/aa99c6a3-a133-416d-badf-6e37de9d7980" />

## Author

**Stefani Yordanova**

- Software Engineering Student with Python | SoftUni
- GitHub: [@StefaniYordanova](https://github.com/StefaniYordanova)
