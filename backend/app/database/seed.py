"""
Utility script to seed the database with mock user, simulation, and optimization data.

Can be run directly:
python -m app.database.seed
"""

import asyncio
from datetime import datetime, timezone, timedelta

from sqlalchemy import select
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from app.core.config import settings
from app.core.security import hash_password
from app.models.user import User
from app.models.simulation import Simulation
from app.models.optimization_result import OptimizationResult


async def seed() -> None:
    print("Connecting to database...")
    engine = create_async_engine(settings.DATABASE_URL, echo=True)
    async_session_factory = async_sessionmaker(
        bind=engine,
        expire_on_commit=False,
    )

    async with async_session_factory() as session:
        # 1. Create or get test user
        email = "analyst@example.com"
        result = await session.execute(select(User).where(User.email == email))
        user = result.scalar_one_or_none()

        if not user:
            print(f"Creating user: {email}...")
            user = User(
                email=email,
                hashed_password=hash_password("password123"),
            )
            session.add(user)
            await session.flush()
        else:
            print(f"User {email} already exists.")

        # 2. Add dummy simulations and optimization results
        sim_count_result = await session.execute(select(Simulation).where(Simulation.user_id == user.id))
        existing_sims = sim_count_result.scalars().all()

        if len(existing_sims) == 0:
            print("Seeding dummy simulations and optimization results...")
            
            # Simulation 1: Standard black tea shipment to Germany
            sim1 = Simulation(
                user_id=user.id,
                tea_density=0.45,
                package_weight=250.0,
                shipment_quantity=20000,
                package_shape="rectangular",
                packaging_material="foil_pouch",
                created_at=(datetime.now(timezone.utc) - timedelta(days=3)).replace(tzinfo=None),
            )
            session.add(sim1)
            await session.flush()

            # Mock results for Simulation 1
            res1_ai = OptimizationResult(
                simulation_id=sim1.id,
                package_length=120.0,
                package_width=80.0,
                package_height=50.0,
                fill_ratio=94.5,
                material_usage_cm2=392.0,
                carton_length=400.0,
                carton_width=300.0,
                carton_height=200.0,
                units_per_carton=24,
                carton_weight_kg=6.5,
                cartons_per_layer=8,
                layers_per_pallet=8,
                cartons_per_pallet=64,
                pallet_height_mm=1750.0,
                container_type="20GP",
                container_utilization=92.1,
                containers_needed=1,
                empty_space_cm3=2300000.0,
                packaging_cost=4200.0,
                freight_cost=2500.0,
                total_cost=6700.0,
                total_savings=1450.0,
                is_recommended=True,
            )
            session.add(res1_ai)

            # Simulation 2: Premium loose leaf green tea shipment to USA
            sim2 = Simulation(
                user_id=user.id,
                tea_density=0.35,
                package_weight=100.0,
                shipment_quantity=50000,
                package_shape="cylindrical",
                packaging_material="tin_canister",
                created_at=(datetime.now(timezone.utc) - timedelta(days=1)).replace(tzinfo=None),
            )
            session.add(sim2)
            await session.flush()

            # Mock results for Simulation 2
            res2_ai = OptimizationResult(
                simulation_id=sim2.id,
                package_length=70.0,  # Diameter for cylindrical
                package_width=70.0,   # Diameter for cylindrical
                package_height=120.0,
                fill_ratio=91.2,
                material_usage_cm2=340.8,
                carton_length=450.0,
                carton_width=350.0,
                carton_height=250.0,
                units_per_carton=36,
                carton_weight_kg=4.2,
                cartons_per_layer=6,
                layers_per_pallet=6,
                cartons_per_pallet=36,
                pallet_height_mm=1650.0,
                container_type="40GP",
                container_utilization=95.4,
                containers_needed=1,
                empty_space_cm3=3100000.0,
                packaging_cost=12500.0,
                freight_cost=4500.0,
                total_cost=17000.0,
                total_savings=3800.0,
                is_recommended=True,
            )
            session.add(res2_ai)

            await session.commit()
            print("Successfully seeded database with dummy simulations!")
        else:
            print("Database already contains simulations. Skipping seeding.")

    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(seed())
