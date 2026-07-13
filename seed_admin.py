from app import app, db, seed_default_admin, seed_default_data

def seed_admin():

    with app.app_context():

        db.create_all()

        seed_default_admin()

        seed_default_data()


if __name__ == "__main__":

    seed_admin()
