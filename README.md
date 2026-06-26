# ShilpSetu — Niche Handmade Marketplace
> *Connecting Hands, Creating Smiles*

ShilpSetu is a web-based platform connecting users with local artisans and skilled craftspeople across India.

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript, Vue.js 3 + Vite |
| Backend API | Node.js + Express.js |
| ML / Recommendations | Python (Flask / FastAPI) |
| Database | SQLite (dev) / MySQL (production) |
| Auth | JWT (JSON Web Tokens) |
| API Style | REST APIs with CORS handling |
| Dev Tools | VS Code, Git & GitHub, npm/pip, Postman |

## Project Structure

```
shilpsetu/
├── frontend/          # Vue.js 3 + Vite frontend
│   ├── src/
│   │   ├── components/
│   │   │   ├── common/    # Navbar, Footer, etc.
│   │   │   ├── customer/  # Cart, Wishlist, etc.
│   │   │   ├── artisan/   # Artisan dashboard components
│   │   │   └── admin/     # Admin panel components
│   │   ├── pages/         # Route-level page components
│   │   ├── layouts/       # Layout wrappers
│   │   ├── services/      # API call helpers
│   │   ├── context/       # Vue stores (Pinia)
│   │   └── assets/        # Images, fonts, icons
│   ├── public/
│   ├── index.html
│   ├── vite.config.js
│   └── package.json
│
├── backend/           # Node.js + Express.js backend
│   ├── controllers/   # Request handlers
│   ├── routes/        # API route definitions
│   ├── models/        # DB models / schema
│   ├── middleware/    # Auth, CORS, error handlers
│   ├── services/      # Business logic
│   ├── utils/         # Helpers
│   ├── app.js
│   └── package.json
│
├── database/          # SQL schema files
│   └── schema.sql
│
└── docs/              # Project documentation
```

## Quick Start

### Frontend
```bash
cd frontend
npm install
npm run dev
```

### Backend
```bash
cd backend
npm install
node app.js
```

### Python ML Service (optional)
```bash
cd ml-service
pip install -r requirements.txt
python app.py
```

## User Roles
- **Customer** — Browse, buy, review, wishlist
- **Artisan/Seller** — List products, manage orders, tell their story
- **Admin** — Verify artisans, moderate products, manage platform

## Development Phases
- **Phase 1 (MVP):** Auth, product listing, cart, orders, artisan profiles
- **Phase 2:** Meet the Maker, GI verification, reviews, multilingual
- **Phase 3:** AI recommendations, social features, live workshops


changes to make 
1.brand for artisans- a particural brand name for artisans
2.artisans filters 
3.add more features
4.documentation margins/fonts