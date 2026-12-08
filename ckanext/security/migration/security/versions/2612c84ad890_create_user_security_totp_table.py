"""Create user_security_totp table

Revision ID: 2612c84ad890
Revises:
Create Date: 2026-12-08 12:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "2612c84ad890"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    # Sites that used the old `ckan security migrate` command already have
    # this table
    if sa.inspect(op.get_bind()).has_table("user_security_totp"):
        return

    op.create_table(
        "user_security_totp",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("user_id", sa.UnicodeText, default=""),
        sa.Column("secret", sa.UnicodeText, default=""),
        sa.Column("last_successful_challenge", sa.DateTime),
    )


def downgrade():
    op.drop_table("user_security_totp")
