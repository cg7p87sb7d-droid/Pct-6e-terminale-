"""Versioned routes of the physique-chimie app.

The group itself is anonymous: the app runs on the seller's machine. What guards the student
routes is the access code they bought (``x-access-code`` header), and the admin routes the
seller's admin code (``x-admin-code`` header, ``PCT_ADMIN_CODE``).
"""

from fastapi import params

dependencies: tuple[params.Depends, ...] = ()
