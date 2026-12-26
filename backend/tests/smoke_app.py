"""Run browser scenarios on their fixture date, even after registration closes."""

from datetime import date

from app.core.clock import use_today
from app.main import app as application


async def app(scope, receive, send):
    with use_today(date(2026, 9, 23)):
        await application(scope, receive, send)
