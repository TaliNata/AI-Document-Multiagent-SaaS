import uuid

from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select, text
from sqlalchemy.exc import IntegrityError

from app.dependencies import CurrentUser
from app.core.database import AsyncSessionLocal
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
)
from app.models import Organization, User
from app.schemas.auth import UserRegister, UserLogin, TokenResponse

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=TokenResponse)
async def register(data: UserRegister):
    organization_id = uuid.uuid4()

    async with AsyncSessionLocal() as session:
        try:
            async with session.begin():
                # Set the organization context for PostgreSQL RLS.
                await session.execute(
                    text("SELECT set_config(" "'app.current_org_id', :org_id, true)"),
                    {"org_id": str(organization_id)},
                )

                organization = Organization(
                    id=organization_id,
                    name=data.organization_name,
                    slug=(
                        f"{data.organization_name.lower().replace(' ', '-')}"
                        f"-{uuid.uuid4().hex[:8]}"
                    ),
                )

                session.add(organization)

                user = User(
                    organization_id=organization_id,
                    email=str(data.email).lower(),
                    hashed_password=hash_password(data.password),
                )

                session.add(user)

                # Send INSERT statements to PostgreSQL.
                await session.flush()

                user_id = user.id

            # Transaction is committed here.

            return TokenResponse(
                access_token=create_access_token(
                    user_id,
                    organization_id,
                )
            )

        except IntegrityError:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered or conflicting data",
            )


@router.post("/login", response_model=TokenResponse)
async def login(data: UserLogin):
    email = str(data.email).lower()

    async with AsyncSessionLocal() as session:
        result = await session.execute(
            text(
                "SELECT id, organization_id, hashed_password, is_active "
                "FROM public.lookup_user_for_login(:email)"
            ),
            {"email": email},
        )

        user = result.mappings().one_or_none()

        if user is None or not verify_password(
            data.password,
            user["hashed_password"],
        ):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
            )

        if not user["is_active"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User account is inactive",
            )

        return TokenResponse(
            access_token=create_access_token(
                user["id"],
                user["organization_id"],
            )
        )


@router.get("/me")
async def get_me(user: CurrentUser):
    return {
        "id": str(user.id),
        "email": user.email,
        "organization_id": str(user.organization_id),
        "is_active": user.is_active,
    }
