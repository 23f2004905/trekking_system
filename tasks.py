import csv
import os
from datetime import datetime


def get_app_context():
    from app import app
    return app


# =========================================================
# DAILY REMINDER
# =========================================================
def send_daily_reminders():
    flask_app = get_app_context()

    with flask_app.app_context():
        from app import treaking_table, booking, User

        open_treks = treaking_table.query.filter(
            treaking_table.status.in_(["Upcoming", "Open"])
        ).all()
        reminders = []

        for trek in open_treks:
            upcoming = booking.query.filter_by(
                treaking_table_id=trek.id,
                status="Booked"
            ).all()

            for b in upcoming:
                user = User.query.get(b.user_id)
                if user:
                    msg = f"Reminder: Trek '{trek.name}' on {b.booking_date} for {user.name}"
                    reminders.append(msg)
                    print(msg)

        log_file = os.path.join(os.path.dirname(__file__), "reminders.log")
        with open(log_file, "a") as f:
            f.write(f"\n--- {datetime.now()} ---\n")
            for r in reminders:
                f.write(r + "\n")

        return {"sent": len(reminders)}


# =========================================================
# MONTHLY REPORT
# =========================================================
def generate_monthly_report():
    flask_app = get_app_context()

    with flask_app.app_context():
        from app import treaking_table, booking, count_active_bookings

        total_treks = treaking_table.query.count()
        completed_treks = treaking_table.query.filter_by(
            status="Completed"
        ).count()
        total_participants = booking.query.filter(
            booking.status.in_(["Booked", "Completed"])
        ).count()

        popular = []
        for trek in treaking_table.query.all():
            cnt = count_active_bookings(trek.id)
            popular.append((trek.name, cnt))

        popular.sort(key=lambda x: x[1], reverse=True)

        html = f"""
        <html>
        <head><title>Monthly Trek Report</title></head>
        <body>
        <h1>TrailScape Monthly Report</h1>
        <p>Generated: {datetime.now().strftime("%Y-%m-%d %H:%M")}</p>
        <h2>Summary</h2>
        <ul>
            <li>Total Treks: {total_treks}</li>
            <li>Completed Treks: {completed_treks}</li>
            <li>Total Participants: {total_participants}</li>
        </ul>
        <h2>Popular Treks</h2>
        <ol>
        """

        for name, cnt in popular[:5]:
            html += f"<li>{name} - {cnt} bookings</li>"

        html += """
        </ol>
        </body>
        </html>
        """

        reports_dir = os.path.join(os.path.dirname(__file__), "reports")
        os.makedirs(reports_dir, exist_ok=True)

        filename = f"report_{datetime.now().strftime('%Y_%m')}.html"
        filepath = os.path.join(reports_dir, filename)

        with open(filepath, "w") as f:
            f.write(html)

        return {"file": filepath}


# =========================================================
# CSV EXPORT
# =========================================================

def export_booking_csv(job_id, user_id):
    flask_app = get_app_context()

    with flask_app.app_context():
        from app import db, booking, ExportJob, User

        user = User.query.get(user_id)
        job = ExportJob.query.get(job_id)

        if not user or not job:
            return

        if user.role == "admin":
            bookings = booking.query.all()
        else:
            bookings = booking.query.filter_by(user_id=user_id).all()

        exports_dir = os.path.join(os.path.dirname(__file__), "exports")
        os.makedirs(exports_dir, exist_ok=True)

        filename = f"bookings_{user_id}_{job_id}.csv"
        filepath = os.path.join(exports_dir, filename)

        with open(filepath, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "ID", "User", "Trek", "Date", "Status", "Payment"
            ])

            for b in bookings:
                writer.writerow([
                    b.id,
                    b.user.name if b.user else "",
                    b.trek.name if b.trek else "",
                    b.booking_date,
                    b.status,
                    b.payment_status
                ])

        job.status = "done"
        job.file_path = filepath
        db.session.commit()

        return {"file": filepath}
