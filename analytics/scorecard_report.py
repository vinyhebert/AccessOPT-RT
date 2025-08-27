# analytics/scorecard_report.py
import os
from datetime import date
from sqlalchemy import create_engine
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

PG_URI = os.getenv("PG_URI", "postgresql+psycopg2://accessops:accessops@postgres:5432/accessops")


def build_scorecard(path: str = "/opt/airflow/artifacts/scorecards/scorecard.pdf"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    c = canvas.Canvas(path, pagesize=A4)
    c.setTitle("AccessOps — Scorecard Semanal")
    c.setFont("Helvetica-Bold", 16)
    c.drawString(40, 800, "Scorecard Semanal — AccessOps")
    c.setFont("Helvetica", 10)
    c.drawString(40, 780, f"Data: {date.today().isoformat()}")
    # TODO: consultar Postgres e montar métricas reais
    c.drawString(40, 740, "Headcount médio vs escala: ...")
    c.drawString(40, 720, "Atrasos: ... | Early leaves: ...")
    c.drawString(40, 700, "Top portas problemáticas: ...")
    c.showPage()
    c.save()

if __name__ == "__main__":
    build_scorecard("./scorecard.pdf")