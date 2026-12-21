
from logging.config import fileConfig

from sqlalchemy import create_engine
from sqlalchemy import pool

from alembic import context

from app.database.base import Base
from app.database.session import DATABASE_URL
from app.models.user import User
from app.models.driver_profile import DriverProfile
from app.models.identity_verification import IdentityVerification
from app.models.driving_licence import DrivingLicence
from app.models.vehicle import Vehicle
from app.models.vehicle_authorization import VehicleAuthorization
from app.models.challan import Challan
from app.models.legal_restriction import LegalRestriction
from app.models.verification_log import VerificationLog
from app.models.access_attempt import AccessAttempt
from app.models.device_registry import DeviceRegistry
from app.models.authorization_token import AuthorizationToken


config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)


target_metadata = Base.metadata


def run_migrations_offline() -> None:

    url = DATABASE_URL.render_as_string(hide_password=False)

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:

    connectable = create_engine(
        DATABASE_URL,
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()

    connectable.dispose()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
