# 🚀 POS-API (Minimarket Management System)

RESTful API untuk sistem kasir minimarket yang dibangun menggunakan **Flask** dan **PostgreSQL**. Project ini dirancang dengan standar industri menggunakan **Application Factory Pattern** dan otomasi data melalui **SQLAlchemy Event Listeners**.

---

## 🛠️ Tech Stack
- **Backend:** Python (Flask)
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Authentication:** Flask-JWT-Extended (JWT)
- **Migrations:** Flask-Migrate (Alembic)
- **Environment:** Python-dotenv

---

## ✨ Key Features

### 1. 🔐 Secure Authentication
Sistem keamanan menggunakan **JSON Web Token (JWT)**. Setiap endpoint sensitif (Member & Transaksi) dilindungi oleh middleware untuk memastikan hanya staff (Admin/Kasir) resmi yang bisa mengakses.

### 2. 👥 Member Management (CRM)
Fitur pengelolaan data pelanggan (Member) yang lengkap dengan sistem tingkatan poin.

### 3. ⚡ Automated Point System (Event Listeners)
Fitur unggulan yang menggunakan **SQLAlchemy Event Listeners**. Sistem akan otomatis menghitung dan menambahkan poin ke akun member setiap kali ada transaksi baru di database tanpa perlu menulis logika tambahan di level controller.
> *Technical Note: Menggunakan Direct SQL Connection di level Listener untuk menghindari ResourceClosedError pada session SQLAlchemy.*

### 4. 📜 Transaction History & Relationships
Menyediakan riwayat belanja per member menggunakan fitur **SQLAlchemy Relationship** (One-to-Many), memudahkan kasir melihat profil loyalitas pelanggan.

---

## 🏗️ Project Structure
```
.
├── app/
│   ├── __init__.py      # Application Factory
│   ├── models.py        # Database Models & Event Listeners
│   ├── routes/          # Blueprints (Auth, Member, Transaction)
│   └── utils/           # Helpers & Decorators
├── migrations/          # Database Versioning
├── docs/                # postman collection
├── .env.example         # Environment Template
├── config.py            # Central Configuration
├── run.py               # Entry Point
└── requirements.txt     # Dependencies
```
# 🚀 Getting Started

## 1. Prerequisites
Python 3.10+
PostgreSQL

## 2. Installation
### 1. Clone repository:
git clone [https://github.com/indra210595/POS-api.git](https://github.com/indra210595/POS-api.git)
cd POS-api

### 2. Setup Virtual Environment:
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

### 3. Install Dependencies:
pip install -r requirements.txt

### 4. Configure .env:
Salin .env.example menjadi .env dan isi dengan kredensial database Anda.

## 3. Database Migration
flask db upgrade

## 4. Run the App
python run.py

---

| Method | EndPoint                     | Description                       | Auth  |
|--------|------------------------------|-----------------------------------|-------|
| POST   | /api/auth/register           | Daftar akun baru                  | No    |
| POST   | /api/auth/login              | Login akun & dapat token          | No    |
| GET    | /api/members                 | Daftar semua member               | Yes   |
| POST   | /api/members                 | Tambah member baru                | Yes   |
| POST   | /api/transactions/bayar      | Proses transaksi & update poin    | Yes   |
| GET    | /api/members/<id>/history    | Daftar semua transaksi            | Yes   |

---

Created with 🔥 by Indra - Bekasi, 2026.

---





